package ma.livreat.catalogueservice.service;

import ma.livreat.catalogueservice.dto.RestaurantRequest;
import ma.livreat.catalogueservice.dto.RestaurantResponse;
import ma.livreat.catalogueservice.exception.ResourceNotFoundException;
import ma.livreat.catalogueservice.model.Restaurant;
import ma.livreat.catalogueservice.repository.RestaurantRepository;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class RestaurantService {
    private final RestaurantRepository restaurantRepository;

    public RestaurantService(RestaurantRepository restaurantRepository) {
        this.restaurantRepository = restaurantRepository;
    }

    public List<RestaurantResponse> findAll(String city) {
        return restaurantRepository.findAll().stream()
                .filter(r -> city == null || r.getCity().equalsIgnoreCase(city))
                .map(RestaurantResponse::from)
                .toList();
    }

    public RestaurantResponse findById(Long id) {
        return RestaurantResponse.from(getRestaurantOrThrow(id));
    }

    public RestaurantResponse create(RestaurantRequest request) {
        Restaurant restaurant = new Restaurant(null, request.name(), request.city(),
                request.cuisine());
        return RestaurantResponse.from(restaurantRepository.save(restaurant));
    }

    private Restaurant getRestaurantOrThrow(Long id) {
        return restaurantRepository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException(
                        "Le restaurant " + id + " n'existe pas"));
    }
}
