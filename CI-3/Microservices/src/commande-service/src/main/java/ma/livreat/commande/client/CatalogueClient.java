package ma.livreat.commande.client;

import ma.livreat.commande.exception.CatalogueUnavailableException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.resilience.annotation.Retryable;
import org.springframework.stereotype.Component;
import org.springframework.web.client.HttpClientErrorException;
import org.springframework.web.client.HttpServerErrorException;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestClient;

import java.util.Optional;

@Component
public class CatalogueClient {

    private static final Logger log = LoggerFactory.getLogger(CatalogueClient.class);

    private final RestClient restClient;

    public CatalogueClient(@Qualifier("catalogueRestClient") RestClient catalogueRestClient) {
        this.restClient = catalogueRestClient;
    }

    @Retryable(includes = CatalogueUnavailableException.class, maxRetries = 2,
            delay = 200, multiplier = 2, jitter = 50)
    public Optional<CatalogueDish> findDish(Long restaurantId, Long dishId) {
        log.info("Appel du Catalogue : plat {} du restaurant {}", dishId, restaurantId);
        try {
            CatalogueDish dish = restClient.get()
                    .uri("/api/v1/restaurants/{restaurantId}/dishes/{dishId}", restaurantId, dishId)
                    .retrieve()
                    .body(CatalogueDish.class);
            return Optional.ofNullable(dish);
        } catch (HttpClientErrorException.NotFound ex) {
            return Optional.empty();
        } catch (ResourceAccessException | HttpServerErrorException ex) {
            log.warn("Échec de l'appel au Catalogue : {}", ex.getMessage());
            throw new CatalogueUnavailableException(ex);
        }
    }
}
