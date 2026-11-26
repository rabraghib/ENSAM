package ma.livreat.catalogueservice.controller;

import jakarta.validation.Valid;
import ma.livreat.catalogueservice.dto.DishRequest;
import ma.livreat.catalogueservice.dto.DishResponse;
import ma.livreat.catalogueservice.service.DishService;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.servlet.support.ServletUriComponentsBuilder;

import java.net.URI;
import java.util.List;

@RestController
@RequestMapping("/api/v1/restaurants/{restaurantId}/dishes")
public class DishController {
    private final DishService dishService;

    public DishController(DishService dishService) {
        this.dishService = dishService;
    }

    @GetMapping // 200 ou 404
    public List<DishResponse> findAll(@PathVariable Long restaurantId) {
        return dishService.findAll(restaurantId);
    }

    @GetMapping("/{dishId}") // 200 ou 404
    public DishResponse findById(@PathVariable Long restaurantId, @PathVariable Long dishId) {
        return dishService.findById(restaurantId, dishId);
    }

    @PostMapping // 201 + Location, ou 400 ou 404
    public ResponseEntity<DishResponse> create(
            @PathVariable Long restaurantId, @Valid @RequestBody DishRequest request) {
        DishResponse created = dishService.create(restaurantId, request);
        URI location = ServletUriComponentsBuilder.fromCurrentRequest()
                .path("/{dishId}")
                .buildAndExpand(created.id())
                .toUri();
        return ResponseEntity.created(location).body(created);
    }

    @PutMapping("/{dishId}") // 200 ou 400 ou 404
    public DishResponse replace(@PathVariable Long restaurantId, @PathVariable Long dishId,
                                @Valid @RequestBody DishRequest request) {
        return dishService.replace(restaurantId, dishId, request);
    }

    @DeleteMapping("/{dishId}") // 204 ou 404
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void delete(@PathVariable Long restaurantId, @PathVariable Long dishId) {
        dishService.delete(restaurantId, dishId);
    }
}
