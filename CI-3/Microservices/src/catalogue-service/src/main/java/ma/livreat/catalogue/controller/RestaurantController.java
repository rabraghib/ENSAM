package ma.livreat.catalogue.controller;

import jakarta.validation.Valid;
import ma.livreat.catalogue.dto.RestaurantRequest;
import ma.livreat.catalogue.dto.RestaurantResponse;
import ma.livreat.catalogue.service.RestaurantService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.servlet.support.ServletUriComponentsBuilder;

import java.net.URI;
import java.util.List;

/**
 * Ressource REST « restaurants » : traduit HTTP et JSON, puis délègue au service.
 */
@RestController
@RequestMapping("/api/v1/restaurants")
public class RestaurantController {

    private final RestaurantService restaurantService;

    public RestaurantController(RestaurantService restaurantService) {
        this.restaurantService = restaurantService;
    }

    // GET /api/v1/restaurants?city=Rabat -> 200
    @GetMapping
    public List<RestaurantResponse> findAll(@RequestParam(required = false) String city) {
        return restaurantService.findAll(city);
    }

    // GET /api/v1/restaurants/{id} -> 200 ou 404
    @GetMapping("/{id}")
    public RestaurantResponse findById(@PathVariable Long id) {
        return restaurantService.findById(id);
    }

    // POST /api/v1/restaurants -> 201 + Location, ou 400
    @PostMapping
    public ResponseEntity<RestaurantResponse> create(
            @Valid @RequestBody RestaurantRequest request) {
        RestaurantResponse created = restaurantService.create(request);
        URI location = ServletUriComponentsBuilder.fromCurrentRequest()
                .path("/{id}")
                .buildAndExpand(created.id())
                .toUri();
        return ResponseEntity.created(location).body(created);
    }
}
