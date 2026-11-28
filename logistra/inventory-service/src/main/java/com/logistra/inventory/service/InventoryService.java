package com.logistra.inventory.service;

import com.logistra.inventory.entity.InventoryItem;
import com.logistra.inventory.repository.InventoryItemRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class InventoryService {

    private final InventoryItemRepository inventoryItemRepository;

    public InventoryService(InventoryItemRepository inventoryItemRepository) {
        this.inventoryItemRepository = inventoryItemRepository;
    }

    @Transactional
    public InventoryItem reserveStock(Long warehouseId, Long productId, Long locationId, int quantity) {
        InventoryItem item = inventoryItemRepository.findByWarehouseIdAndProductIdAndLocationId(warehouseId, productId, locationId)
                .orElseThrow(() -> new RuntimeException("Stock not found"));

        if (item.getAvailableQuantity() < quantity) {
            throw new RuntimeException("Insufficient stock");
        }

        item.setReservedQuantity(item.getReservedQuantity() + quantity);
        item.calculateAvailableQuantity();
        
        // Optimistic locking handles concurrent modifications here automatically due to @Version
        return inventoryItemRepository.save(item);
    }
    
    @Transactional
    public InventoryItem confirmStockDeduction(Long warehouseId, Long productId, Long locationId, int quantity) {
        InventoryItem item = inventoryItemRepository.findByWarehouseIdAndProductIdAndLocationId(warehouseId, productId, locationId)
                .orElseThrow(() -> new RuntimeException("Stock not found"));

        if (item.getReservedQuantity() < quantity) {
            throw new RuntimeException("Invalid reservation deduction");
        }

        item.setReservedQuantity(item.getReservedQuantity() - quantity);
        item.setQuantity(item.getQuantity() - quantity);
        item.calculateAvailableQuantity();
        
        return inventoryItemRepository.save(item);
    }
    
    @Transactional
    public InventoryItem releaseStockReservation(Long warehouseId, Long productId, Long locationId, int quantity) {
        InventoryItem item = inventoryItemRepository.findByWarehouseIdAndProductIdAndLocationId(warehouseId, productId, locationId)
                .orElseThrow(() -> new RuntimeException("Stock not found"));

        if (item.getReservedQuantity() < quantity) {
            throw new RuntimeException("Cannot release more than reserved");
        }

        item.setReservedQuantity(item.getReservedQuantity() - quantity);
        item.calculateAvailableQuantity();
        
        return inventoryItemRepository.save(item);
    }
}
