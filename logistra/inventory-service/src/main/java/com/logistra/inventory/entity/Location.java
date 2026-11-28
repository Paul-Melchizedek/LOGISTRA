package com.logistra.inventory.entity;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Entity
@Table(name = "locations")
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class Location {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "warehouse_id", nullable = false)
    private Warehouse warehouse;
    
    @Column(length = 50)
    private String zone;
    
    @Column(length = 50)
    private String rack;
    
    @Column(length = 50)
    private String shelf;
    
    @Column(length = 50)
    private String bin;
    
    @Column(nullable = false)
    private boolean active = true;
}
