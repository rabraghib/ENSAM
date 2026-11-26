package ma.livreat.catalogueservice.service;

import ma.livreat.catalogueservice.dto.DishRequest;
import ma.livreat.catalogueservice.dto.DishResponse;
import ma.livreat.catalogueservice.exception.ResourceNotFoundException;
import ma.livreat.catalogueservice.model.Dish;
import ma.livreat.catalogueservice.repository.DishRepository;
import ma.livreat.catalogueservice.repository.RestaurantRepository;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class DishService {
    private final DishRepository dishRepository;
    private final RestaurantRepository restaurantRepository;

    public DishService(DishRepository dishRepository, RestaurantRepository restaurantRepository) {
        this.dishRepository = dishRepository;
        this.restaurantRepository = restaurantRepository;
    }

    public List<DishResponse> findAll(Long restaurantId) {
        checkRestaurantExists(restaurantId);
        return dishRepository.findByRestaurantId(restaurantId).stream()
                .map(DishResponse::from)
                .toList();
    }

    public DishResponse findById(Long restaurantId, Long dishId) {
        return DishResponse.from(getDishOrThrow(restaurantId, dishId));
    }

    public DishResponse create(Long restaurantId, DishRequest request) {
        checkRestaurantExists(restaurantId);
        Dish dish = new Dish(null, restaurantId, request.name(), request.price(), request.available());
        return DishResponse.from(dishRepository.save(dish));
    }

    public DishResponse replace(Long restaurantId, Long dishId, DishRequest request) {
        getDishOrThrow(restaurantId, dishId);
        Dish dish = new Dish(dishId, restaurantId, request.name(), request.price(), request.available());
        return DishResponse.from(dishRepository.save(dish));
    }

    public void delete(Long restaurantId, Long dishId) {
        getDishOrThrow(restaurantId, dishId);
        dishRepository.deleteById(dishId);
    }

    private Dish getDishOrThrow(Long restaurantId, Long dishId) {
        checkRestaurantExists(restaurantId);
        return dishRepository.findById(dishId)
                .filter(d -> restaurantId.equals(d.getRestaurantId()))
                .orElseThrow(() -> new ResourceNotFoundException(
                        "Le plat " + dishId + " n'existe pas pour le restaurant " + restaurantId));
    }

    private void checkRestaurantExists(Long restaurantId) {
        if (!restaurantRepository.existsById(restaurantId)) {
            throw new ResourceNotFoundException("Le restaurant " + restaurantId + " n'existe pas");
        }
    }
}
