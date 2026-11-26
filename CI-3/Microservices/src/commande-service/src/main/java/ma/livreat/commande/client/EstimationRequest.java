package ma.livreat.commande.client;

/**
 * Corps de la requête envoyée au service Livraison (POST /api/v1/estimations).
 * Ce record recopie le contrat du service Livraison, écrit en Python : aucune classe n'est partagée.
 */
public record EstimationRequest(String deliveryAddress, int itemCount) {
}
