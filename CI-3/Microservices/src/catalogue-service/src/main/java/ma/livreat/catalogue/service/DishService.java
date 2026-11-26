package ma.livreat.catalogue.service;

import ma.livreat.catalogue.dto.DishRequest;
import ma.livreat.catalogue.dto.DishResponse;
import ma.livreat.catalogue.exception.ResourceNotFoundException;
import ma.livreat.catalogue.model.Dish;
import ma.livreat.catalogue.repository.DishRepository;
import ma.livreat.catalogue.repository.RestaurantRepository;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * Règles métier liées aux plats d'un restaurant.
 * Un plat n'existe qu'au sein de son restaurant : chaque opération vérifie ce lien.
 */
@Service
public class DishService {

    private final DishRepository dishRepository;
    private final RestaurantRepository restaurantRepository;

    public DishService(DishRepository dishRepository,
                       RestaurantRepository restaurantRepository) {
        this.dishRepository = dishRepository;
        this.restaurantRepository = restaurantRepository;
    }

    public List<DishResponse> findByRestaurant(Long restaurantId, Boolean available) {
        checkRestaurantExists(restaurantId);
        return dishRepository.findByRestaurantId(restaurantId).stream()
                .filter(d -> available == null || d.isAvailable() == available)
                .map(DishResponse::from)
                .toList();
    }

    public DishResponse findById(Long restaurantId, Long dishId) {
        return DishResponse.from(getDishOrThrow(restaurantId, dishId));
    }

    public DishResponse create(Long restaurantId, DishRequest request) {
        checkRestaurantExists(restaurantId);
        Dish dish = new Dish(null, restaurantId, request.name(), request.price(),
                request.available());
        return DishResponse.from(dishRepository.save(dish));
    }

    public DishResponse replace(Long restaurantId, Long dishId, DishRequest request) {
        Dish dish = getDishOrThrow(restaurantId, dishId);
        dish.setName(request.name());
        dish.setPrice(request.price());
        dish.setAvailable(request.available());
        return DishResponse.from(dishRepository.save(dish));
    }

    public void delete(Long restaurantId, Long dishId) {
        Dish dish = getDishOrThrow(restaurantId, dishId);
        dishRepository.deleteById(dish.getId());
    }

    private void checkRestaurantExists(Long restaurantId) {
        if (!restaurantRepository.existsById(restaurantId)) {
            throw new ResourceNotFoundException(
                    "Le restaurant " + restaurantId + " n'existe pas");
        }
    }

    private Dish getDishOrThrow(Long restaurantId, Long dishId) {
        checkRestaurantExists(restaurantId);
        return dishRepository.findById(dishId)
                .filter(d -> d.getRestaurantId().equals(restaurantId))
                .orElseThrow(() -> new ResourceNotFoundException(
                        "Le plat " + dishId + " n'existe pas dans le restaurant " + restaurantId));
    }
}
