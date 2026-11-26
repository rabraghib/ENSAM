package ma.livreat.commande.client;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientException;

import java.util.Optional;

/**
 * Client du service Livraison (Python / FastAPI) : seul endroit de Commande qui connaît son URI.
 */
@Component
public class LivraisonClient {

    private static final Logger log = LoggerFactory.getLogger(LivraisonClient.class);

    private final RestClient restClient;

    public LivraisonClient(@Qualifier("livraisonRestClient") RestClient livraisonRestClient) {
        this.restClient = livraisonRestClient;
    }

    /**
     * Demande une estimation de livraison.
     * L'estimation est une information secondaire : si le service Livraison est injoignable, trop lent
     * ou répond une erreur, on renvoie Optional.empty() et la commande est créée sans estimation.
     */
    public Optional<DeliveryEstimate> estimate(String deliveryAddress, int itemCount) {
        try {
            DeliveryEstimate estimate = restClient.post()
                    .uri("/api/v1/estimations")
                    .body(new EstimationRequest(deliveryAddress, itemCount))
                    .retrieve()
                    .body(DeliveryEstimate.class);
            return Optional.ofNullable(estimate);
        } catch (RestClientException ex) {
            log.warn("Estimation de livraison indisponible : {}", ex.getClass().getSimpleName());
            return Optional.empty();
        }
    }
}
