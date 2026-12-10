package ma.livreat.commande.service;

import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;
import ma.livreat.commande.client.CatalogueClient;
import ma.livreat.commande.client.CatalogueDish;
import ma.livreat.commande.client.LivraisonClient;
import ma.livreat.commande.dto.OrderLineRequest;
import ma.livreat.commande.dto.OrderRequest;
import ma.livreat.commande.dto.OrderResponse;
import ma.livreat.commande.event.OrderCreatedEvent;
import ma.livreat.commande.event.OrderEventPublisher;
import ma.livreat.commande.exception.InvalidOrderLineException;
import ma.livreat.commande.exception.InvalidStatusTransitionException;
import ma.livreat.commande.exception.ResourceNotFoundException;
import ma.livreat.commande.model.Order;
import ma.livreat.commande.model.OrderLine;
import ma.livreat.commande.model.OrderStatus;
import ma.livreat.commande.repository.OrderRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.concurrent.ConcurrentHashMap;

/**
 * Règles métier du cycle de vie d'une commande.
 */
@Service
public class OrderService {

    private static final Logger log = LoggerFactory.getLogger(OrderService.class);

    private final OrderRepository orderRepository;
    private final CatalogueClient catalogueClient;
    private final LivraisonClient livraisonClient;
    private final OrderEventPublisher orderEventPublisher;
    private final Counter ordersCreated;
    private final ConcurrentHashMap<String, Long> orderIdsByKey = new ConcurrentHashMap<>();

    public OrderService(OrderRepository orderRepository, CatalogueClient catalogueClient,
                        LivraisonClient livraisonClient,
                        OrderEventPublisher orderEventPublisher, MeterRegistry meterRegistry) {
        this.orderRepository = orderRepository;
        this.catalogueClient = catalogueClient;
        this.livraisonClient = livraisonClient;
        this.orderEventPublisher = orderEventPublisher;
        this.ordersCreated = Counter.builder("livreat.orders.created")
                .description("Commandes enregistrées")
                .register(meterRegistry);
    }

    public List<OrderResponse> findAll(OrderStatus status) {
        return orderRepository.findAll().stream()
                .filter(o -> status == null || o.getStatus() == status)
                .map(OrderResponse::from)
                .toList();
    }

    public OrderResponse findById(Long id) {
        return OrderResponse.from(getOrderOrThrow(id));
    }

    public OrderResponse create(OrderRequest request) {
        List<OrderLine> lines = request.lines().stream()
                .map(line -> toOrderLine(request.restaurantId(), line))
                .toList();
        Order order = new Order(request.restaurantId(), request.customerName(),
                request.deliveryAddress(), lines);
        int itemCount = request.lines().stream().mapToInt(OrderLineRequest::quantity).sum();
        livraisonClient.estimate(request.deliveryAddress(), itemCount)
                .ifPresent(estimate -> order.setDeliveryEstimate(estimate.estimatedMinutes(), estimate.deliveryFee()));
        Order saved = orderRepository.save(order);
        ordersCreated.increment();
        log.info("Commande {} créée (estimation disponible : {})",
                saved.getId(), saved.getEstimatedMinutes() != null);
        orderEventPublisher.publish(OrderCreatedEvent.of(saved));
        return OrderResponse.from(saved);
    }

    public OrderResponse create(OrderRequest request, String idempotencyKey) {
        if (idempotencyKey == null || idempotencyKey.isBlank()) {
            return create(request);
        }
        Long orderId = orderIdsByKey.computeIfAbsent(idempotencyKey, key -> create(request).id());
        return findById(orderId);
    }

    private OrderLine toOrderLine(Long restaurantId, OrderLineRequest line) {
        Long dishId = line.dishId();
        CatalogueDish dish = catalogueClient.findDish(restaurantId, dishId)
                .orElseThrow(() -> new InvalidOrderLineException(
                        "Le plat " + dishId + " n'existe pas dans le restaurant " + restaurantId));
        if (!dish.available()) {
            throw new InvalidOrderLineException(
                    "Le plat " + dishId + " (" + dish.name() + ") n'est pas disponible");
        }
        return new OrderLine(dishId, line.quantity(), dish.price());
    }

    public OrderResponse updateStatus(Long id, OrderStatus newStatus) {
        Order order = getOrderOrThrow(id);
        // PUT est idempotent : redemander le statut actuel (cas d'un retry) ne change rien
        if (order.getStatus() == newStatus) {
            return OrderResponse.from(order);
        }
        if (!order.getStatus().canTransitionTo(newStatus)) {
            throw new InvalidStatusTransitionException(id, order.getStatus(), newStatus);
        }
        order.setStatus(newStatus);
        return OrderResponse.from(orderRepository.save(order));
    }

    private Order getOrderOrThrow(Long id) {
        return orderRepository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException(
                        "La commande " + id + " n'existe pas"));
    }
}
