package ma.livreat.commande.client;

/**
 * Réponse du service Livraison : durée totale estimée (préparation + trajet) et frais de livraison en DH.
 */
public record DeliveryEstimate(int estimatedMinutes, int deliveryFee) {
}
