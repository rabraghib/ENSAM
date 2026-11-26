package ma.livreat.commande.dto;

import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Positive;

/**
 * DTO d'entrée : une ligne de la commande envoyée par le client.
 */
public record OrderLineRequest(
        @NotNull(message = "l'identifiant du plat est obligatoire") Long dishId,
        @NotNull(message = "la quantité est obligatoire")
        @Positive(message = "la quantité doit être strictement positive") Integer quantity) {
}
