package ma.livreat.catalogue.controller;

import jakarta.validation.Valid;
import ma.livreat.catalogue.dto.DishRequest;
import ma.livreat.catalogue.dto.DishResponse;
import ma.livreat.catalogue.service.DishService;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.servlet.support.ServletUriComponentsBuilder;

import java.net.URI;
import java.util.List;

/**
 * Sous-ressource REST « plats » d'un restaurant.
 */
@RestController
@RequestMapping("/api/v1/restaurants/{restaurantId}/dishes")
public class DishController {

    private final DishService dishService;

    public DishController(DishService dishService) {
        this.dishService = dishService;
    }

    // GET .../dishes?available=true -> 200 ou 404 (restaurant absent)
    @GetMapping
    public List<DishResponse> findByRestaurant(
            @PathVariable Long restaurantId,
            @RequestParam(required = false) Boolean available) {
        return dishService.findByRestaurant(restaurantId, available);
    }

    // GET .../dishes/{dishId} -> 200 ou 404
    @GetMapping("/{dishId}")
    public DishResponse findById(@PathVariable Long restaurantId, @PathVariable Long dishId) {
        return dishService.findById(restaurantId, dishId);
    }

    // POST .../dishes -> 201 + Location, 400 ou 404
    @PostMapping
    public ResponseEntity<DishResponse> create(
            @PathVariable Long restaurantId,
            @Valid @RequestBody DishRequest request) {
        DishResponse created = dishService.create(restaurantId, request);
        URI location = ServletUriComponentsBuilder.fromCurrentRequest()
                .path("/{dishId}")
                .buildAndExpand(created.id())
                .toUri();
        return ResponseEntity.created(location).body(created);
    }

    // PUT .../dishes/{dishId} -> 200, 400 ou 404
    @PutMapping("/{dishId}")
    public DishResponse replace(@PathVariable Long restaurantId, @PathVariable Long dishId,
                                @Valid @RequestBody DishRequest request) {
        return dishService.replace(restaurantId, dishId, request);
    }

    // DELETE .../dishes/{dishId} -> 204 ou 404
    @DeleteMapping("/{dishId}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void delete(@PathVariable Long restaurantId, @PathVariable Long dishId) {
        dishService.delete(restaurantId, dishId);
    }
}
