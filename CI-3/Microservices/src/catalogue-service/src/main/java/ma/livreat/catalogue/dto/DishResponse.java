package ma.livreat.catalogue.dto;

import ma.livreat.catalogue.model.Dish;

import java.math.BigDecimal;

/**
 * DTO de sortie : la représentation JSON d'un plat.
 */
public record DishResponse(Long id, Long restaurantId, String name, BigDecimal price, boolean available) {

    public static DishResponse from(Dish dish) {
        return new DishResponse(
                dish.getId(),
                dish.getRestaurantId(),
                dish.getName(),
                dish.getPrice(),
                dish.isAvailable());
    }
}
