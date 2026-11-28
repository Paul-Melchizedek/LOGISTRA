package com.logistra.inventory.repository;

import com.logistra.inventory.entity.InventoryItem;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface InventoryItemRepository extends JpaRepository<InventoryItem, Long> {
    List<InventoryItem> findByWarehouseId(Long warehouseId);
    List<InventoryItem> findByProductId(Long productId);
    Optional<InventoryItem> findByWarehouseIdAndProductIdAndLocationId(Long warehouseId, Long productId, Long locationId);
}
