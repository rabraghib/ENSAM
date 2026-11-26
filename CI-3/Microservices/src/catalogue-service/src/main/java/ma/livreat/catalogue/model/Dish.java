package ma.livreat.catalogue.model;

import java.math.BigDecimal;

/**
 * Modèle interne : un plat proposé au menu d'un restaurant.
 * Le service Catalogue est le propriétaire du prix et de la disponibilité.
 */
public class Dish {

    private Long id;
    private Long restaurantId;
    private String name;
    private BigDecimal price;
    private boolean available;

    public Dish(Long id, Long restaurantId, String name, BigDecimal price, boolean available) {
        this.id = id;
        this.restaurantId = restaurantId;
        this.name = name;
        this.price = price;
        this.available = available;
    }

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public Long getRestaurantId() { return restaurantId; }

    public String getName() { return name; }
    public void setName(String name) { this.name = name; }

    public BigDecimal getPrice() { return price; }
    public void setPrice(BigDecimal price) { this.price = price; }

    public boolean isAvailable() { return available; }
    public void setAvailable(boolean available) { this.available = available; }
}
