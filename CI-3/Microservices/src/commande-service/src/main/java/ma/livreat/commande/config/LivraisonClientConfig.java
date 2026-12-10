package ma.livreat.commande.config;

import io.micrometer.observation.ObservationRegistry;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.client.SimpleClientHttpRequestFactory;
import org.springframework.web.client.RestClient;

import java.time.Duration;

/**
 * Configuration du client HTTP utilisé pour appeler le service Livraison (Python / FastAPI).
 * Les délais sont plus courts que pour le Catalogue : l'estimation n'est qu'un plus, elle ne doit pas
 * ralentir la prise de commande.
 */
@Configuration
public class LivraisonClientConfig {

    @Bean
    public RestClient livraisonRestClient(
            @Value("${livreat.livraison.base-url}") String baseUrl,
            @Value("${livreat.livraison.connect-timeout-ms}") long connectTimeoutMs,
            @Value("${livreat.livraison.read-timeout-ms}") long readTimeoutMs,
            ObservationRegistry observationRegistry) {

        SimpleClientHttpRequestFactory factory = new SimpleClientHttpRequestFactory();
        factory.setConnectTimeout(Duration.ofMillis(connectTimeoutMs));
        factory.setReadTimeout(Duration.ofMillis(readTimeoutMs));

        return RestClient.builder()
                .baseUrl(baseUrl)
                .requestFactory(factory)
                .observationRegistry(observationRegistry)
                .build();
    }
}
