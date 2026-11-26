package ma.livreat.catalogueservice.repository;

import ma.livreat.catalogueservice.model.Dish;
import org.springframework.stereotype.Repository;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;

@Repository
public class DishRepository {
    private final Map<Long, Dish> dishes = new ConcurrentHashMap<>();
    private final AtomicLong sequence = new AtomicLong();

    public List<Dish> findAll() {
        return new ArrayList<>(dishes.values());
    }

    public List<Dish> findByRestaurantId(Long restaurantId) {
        return dishes.values().stream()
                .filter(dish -> restaurantId.equals(dish.getRestaurantId()))
                .toList();
    }

    public Optional<Dish> findById(Long id) {
        return Optional.ofNullable(dishes.get(id));
    }

    public boolean existsById(Long id) {
        return dishes.containsKey(id);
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
