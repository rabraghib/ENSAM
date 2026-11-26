package ma.livreat.catalogue.exception;

/**
 * Levée par la couche service quand une ressource demandée n'existe pas.
 * Elle sera traduite en 404 Not Found par le GlobalExceptionHandler.
 */
public class ResourceNotFoundException extends RuntimeException {

    public ResourceNotFoundException(String message) {
        super(message);
    }
}
