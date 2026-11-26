package ma.livreat.catalogueservice.controller;

import jakarta.validation.Valid;
import ma.livreat.catalogueservice.dto.RestaurantRequest;
import ma.livreat.catalogueservice.dto.RestaurantResponse;
import ma.livreat.catalogueservice.service.RestaurantService;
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

@RestController
@RequestMapping("/api/v1/restaurants")
public class RestaurantController {
    private final RestaurantService restaurantService;

    public RestaurantController(RestaurantService restaurantService) {
        this.restaurantService = restaurantService;
    }

    @GetMapping // 200
    public List<RestaurantResponse> findAll(@RequestParam(required = false) String city) {
        return restaurantService.findAll(city);
    }

    @GetMapping("/{id}") // 200 ou 404
    public RestaurantResponse findById(@PathVariable Long id) {
        return restaurantService.findById(id);
    }

    @PostMapping // 201 + Location, ou 400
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
