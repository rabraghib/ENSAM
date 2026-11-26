package ma.livreat.catalogue.dto;

import jakarta.validation.constraints.NotBlank;

/**
 * DTO d'entrée : ce que le client envoie pour créer un restaurant.
 * Pas d'identifiant : c'est le service qui l'attribue.
 */
public record RestaurantRequest(
        @NotBlank(message = "le nom est obligatoire") String name,
        @NotBlank(message = "la ville est obligatoire") String city,
        @NotBlank(message = "le type de cuisine est obligatoire") String cuisine) {
}
