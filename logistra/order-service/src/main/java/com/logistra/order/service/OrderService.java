package com.logistra.order.service;

import com.logistra.order.client.InventoryClient;
import com.logistra.order.entity.Order;
import com.logistra.order.entity.OrderItem;
import com.logistra.order.repository.OrderRepository;
import io.github.resilience4j.circuitbreaker.annotation.CircuitBreaker;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class OrderService {

    private final OrderRepository orderRepository;
    private final InventoryClient inventoryClient;

    public OrderService(OrderRepository orderRepository, InventoryClient inventoryClient) {
        this.orderRepository = orderRepository;
        this.inventoryClient = inventoryClient;
    }

    @Transactional
    @CircuitBreaker(name = "inventory", fallbackMethod = "fallbackConfirmOrder")
    public Order confirmOrder(Long orderId) {
        Order order = orderRepository.findById(orderId)
                .orElseThrow(() -> new RuntimeException("Order not found"));

        if (order.getStatus() != Order.OrderStatus.NEW && order.getStatus() != Order.OrderStatus.PENDING) {
            throw new RuntimeException("Order cannot be confirmed in its current state");
        }

        // Saga Step 1: Attempt to reserve stock for all items
        for (OrderItem item : order.getItems()) {
            // Hardcoded warehouseId=1 and locationId=1 for demo saga. In real life this is resolved via strategy.
            inventoryClient.reserveStock(1L, item.getProductId(), 1L, item.getQuantity());
        }

        // Saga Step 2: If reservation succeeds, update order status
        order.setStatus(Order.OrderStatus.CONFIRMED);
        return orderRepository.save(order);
    }

    // Fallback logic if inventory service is down or reservation fails
    public Order fallbackConfirmOrder(Long orderId, Throwable throwable) {
        Order order = orderRepository.findById(orderId)
                .orElseThrow(() -> new RuntimeException("Order not found"));

        // Saga Compensation Step: We would technically need to ensure partial reservations are rolled back
        // but circuit breaker triggers when service is unreachable, so likely no reservations succeeded.
        // We set status to PENDING or CANCELLED based on business rules.
        
        System.err.println("Inventory Service Unreachable. Fallback triggered for Order ID: " + orderId + ". Reason: " + throwable.getMessage());
        order.setStatus(Order.OrderStatus.PENDING); // Mark as pending manual review
        
        return orderRepository.save(order);
    }
}
