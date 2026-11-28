package com.logistra.order.client;

import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;

@FeignClient(name = "inventory-service", path = "/api/inventory")
public interface InventoryClient {

    @PostMapping("/reserve")
    ResponseEntity<Void> reserveStock(
            @RequestParam("warehouseId") Long warehouseId,
            @RequestParam("productId") Long productId,
            @RequestParam("locationId") Long locationId,
            @RequestParam("quantity") int quantity
    );

    @PostMapping("/release")
    ResponseEntity<Void> releaseStock(
            @RequestParam("warehouseId") Long warehouseId,
            @RequestParam("productId") Long productId,
            @RequestParam("locationId") Long locationId,
            @RequestParam("quantity") int quantity
    );
}
