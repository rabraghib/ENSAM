package ma.livreat.commande.client;

import io.github.resilience4j.circuitbreaker.CallNotPermittedException;
import io.github.resilience4j.circuitbreaker.CircuitBreaker;
import io.github.resilience4j.circuitbreaker.CircuitBreakerConfig;
import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.Gauge;
import io.micrometer.core.instrument.MeterRegistry;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientException;

import java.time.Duration;
import java.util.Optional;

/**
 * Client du service Livraison (Python / FastAPI) : seul endroit de Commande qui connaît son URI.
 */
@Component
public class LivraisonClient {

    private static final Logger log = LoggerFactory.getLogger(LivraisonClient.class);

    private final RestClient restClient;
    private final CircuitBreaker circuitBreaker;
    private final Counter fallbackCounter;

    public LivraisonClient(@Qualifier("livraisonRestClient") RestClient livraisonRestClient,
                            MeterRegistry meterRegistry) {
        this.restClient = livraisonRestClient;
        this.circuitBreaker = CircuitBreaker.of("livraison", CircuitBreakerConfig.custom()
                .slidingWindowSize(4)
                .minimumNumberOfCalls(4)
                .failureRateThreshold(50)
                .waitDurationInOpenState(Duration.ofSeconds(10))
                .permittedNumberOfCallsInHalfOpenState(1)
                .build());
        circuitBreaker.getEventPublisher().onStateTransition(
                event -> log.warn("Disjoncteur Livraison : {}", event.getStateTransition()));
        this.fallbackCounter = Counter.builder("livreat.estimation.fallback")
                .description("Commandes créées sans estimation de livraison")
                .register(meterRegistry);
        Gauge.builder("livreat.livraison.circuit.open", circuitBreaker,
                        breaker -> breaker.getState() == CircuitBreaker.State.OPEN ? 1 : 0)
                .description("1 si le disjoncteur du service Livraison est ouvert")
                .register(meterRegistry);
    }

    /**
     * Demande une estimation de livraison.
     * L'estimation est une information secondaire : si le service Livraison est injoignable, trop lent
     * ou répond une erreur, on renvoie Optional.empty() et la commande est créée sans estimation.
     */
    public Optional<DeliveryEstimate> estimate(String deliveryAddress, int itemCount) {
        try {
            DeliveryEstimate estimate = circuitBreaker.executeSupplier(() -> restClient.post()
                    .uri("/api/v1/estimations")
                    .body(new EstimationRequest(deliveryAddress, itemCount))
                    .retrieve()
                    .requiredBody(DeliveryEstimate.class));
            return Optional.of(estimate);
        } catch (CallNotPermittedException ex) {
            log.warn("Disjoncteur ouvert : estimation de livraison ignorée");
            fallbackCounter.increment();
            return Optional.empty();
        } catch (RestClientException ex) {
            log.warn("Estimation de livraison indisponible : {}", ex.getMessage());
            fallbackCounter.increment();
            return Optional.empty();
        }
    }
}
