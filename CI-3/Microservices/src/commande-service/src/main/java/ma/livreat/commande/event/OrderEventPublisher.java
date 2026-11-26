package ma.livreat.commande.event;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Component;

/**
 * Seul endroit du service Commande qui connaît Kafka.
 */
@Component
public class OrderEventPublisher {

    public static final String TOPIC = "commandes.creees";

    private static final Logger log = LoggerFactory.getLogger(OrderEventPublisher.class);

    private final KafkaTemplate<String, OrderCreatedEvent> kafka;

    public OrderEventPublisher(KafkaTemplate<String, OrderCreatedEvent> kafka) {
        this.kafka = kafka;
    }

    public void publish(OrderCreatedEvent event) {
        // À COMPLÉTER : envoyer l'événement dans le topic TOPIC, avec l'identifiant de la commande
        // comme clé, et journaliser le résultat (partition et offset, ou l'erreur) dans whenComplete.
    }
}
