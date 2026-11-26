package ma.livreat.catalogue.config;

import ma.livreat.catalogue.model.Dish;
import ma.livreat.catalogue.model.Restaurant;
import ma.livreat.catalogue.repository.DishRepository;
import ma.livreat.catalogue.repository.RestaurantRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

import java.math.BigDecimal;

/**
 * Jeu de données de démonstration, rechargé à chaque démarrage du service.
 * Les données sont en mémoire : sans ce chargement, il faudrait recréer
 * restaurants et plats après chaque redémarrage du Catalogue.
 */
@Component
public class DemoDataLoader implements CommandLineRunner {

    private final RestaurantRepository restaurantRepository;
    private final DishRepository dishRepository;

    public DemoDataLoader(RestaurantRepository restaurantRepository,
                          DishRepository dishRepository) {
        this.restaurantRepository = restaurantRepository;
        this.dishRepository = dishRepository;
    }

    @Override
    public void run(String... args) {
        // Restaurants 1 et 2
        Restaurant darTajine = restaurantRepository.save(
                new Restaurant(null, "Dar Tajine", "Rabat", "marocaine"));
        Restaurant pizzaAtlas = restaurantRepository.save(
                new Restaurant(null, "Pizza Atlas", "Casablanca", "italienne"));

        // Plats 1 à 4 : le plat 3 est indisponible, le plat 4 est chez Pizza Atlas
        dishRepository.save(new Dish(null, darTajine.getId(), "Tajine poulet citron",
                new BigDecimal("75.00"), true));
        dishRepository.save(new Dish(null, darTajine.getId(), "Couscous royal",
                new BigDecimal("95.00"), true));
        dishRepository.save(new Dish(null, darTajine.getId(), "Pastilla au poulet",
                new BigDecimal("60.00"), false));
        dishRepository.save(new Dish(null, pizzaAtlas.getId(), "Pizza margherita",
                new BigDecimal("55.00"), true));
    }
}
