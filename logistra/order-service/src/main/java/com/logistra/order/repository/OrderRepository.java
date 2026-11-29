package com.logistra.order.repository;

import com.logistra.order.entity.Order;
import com.logistra.order.entity.OrderItem;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.Optional;

public interface OrderRepository extends JpaRepository<Order, Long> {
    Optional<Order> findByOrderNumber(String orderNumber);
}

interface OrderItemRepository extends JpaRepository<OrderItem, Long> {
}
