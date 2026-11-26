package ma.livreat.catalogue.repository;

import ma.livreat.catalogue.model.Dish;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;

/**
 * Accès aux données des plats, stockés en mémoire.
 */
@Repository
public class DishRepository {

    private final Map<Long, Dish> dishes = new ConcurrentHashMap<>();
    private final AtomicLong sequence = new AtomicLong();

    public List<Dish> findByRestaurantId(Long restaurantId) {
        return dishes.values().stream()
                .filter(dish -> dish.getRestaurantId().equals(restaurantId))
                .toList();
    }

    public Optional<Dish> findById(Long id) {
        return Optional.ofNullable(dishes.get(id));
    }

    public Dish save(Dish dish) {
        if (dish.getId() == null) {
            dish.setId(sequence.incrementAndGet());
        }
        dishes.put(dish.getId(), dish);
        return dish;
    }

    public void deleteById(Long id) {
        dishes.remove(id);
    }
}
