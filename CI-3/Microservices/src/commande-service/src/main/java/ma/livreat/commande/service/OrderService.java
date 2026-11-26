package ma.livreat.commande.service;

import ma.livreat.commande.dto.OrderRequest;
import ma.livreat.commande.dto.OrderResponse;
import ma.livreat.commande.exception.InvalidStatusTransitionException;
import ma.livreat.commande.exception.ResourceNotFoundException;
import ma.livreat.commande.model.Order;
import ma.livreat.commande.model.OrderLine;
import ma.livreat.commande.model.OrderStatus;
import ma.livreat.commande.repository.OrderRepository;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * Règles métier du cycle de vie d'une commande.
 */
@Service
public class OrderService {

    private final OrderRepository orderRepository;

    public OrderService(OrderRepository orderRepository) {
        this.orderRepository = orderRepository;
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
                .map(l -> new OrderLine(l.dishId(), l.quantity(), l.unitPrice()))
                .toList();
        Order order = new Order(request.restaurantId(), request.customerName(),
                request.deliveryAddress(), lines);
        return OrderResponse.from(orderRepository.save(order));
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
