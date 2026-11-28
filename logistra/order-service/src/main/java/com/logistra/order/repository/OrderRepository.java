package com.logistra.order.repository;

import com.logistra.order.entity.Order;
import com.logistra.order.entity.OrderItem;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface OrderRepository extends JpaRepository<Order, Long> {
    Optional<Order> findByOrderNumber(String orderNumber);
}

@Repository
interface OrderItemRepository extends JpaRepository<OrderItem, Long> {
}
