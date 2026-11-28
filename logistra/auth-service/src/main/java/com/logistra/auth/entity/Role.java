package com.logistra.auth.entity;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Entity
@Table(name = "roles")
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class Role {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Enumerated(EnumType.STRING)
    @Column(nullable = false, unique = true, length = 50)
    private RoleType name;

    public Role(RoleType name) {
        this.name = name;
    }

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public RoleType getName() {
        return name;
    }

    public void setName(RoleType name) {
        this.name = name;
    }

    public static RoleBuilder builder() {
        return new RoleBuilder();
    }

    public static class RoleBuilder {
        private Long id;
        private RoleType name;

        public RoleBuilder id(Long id) {
            this.id = id;
            return this;
        }

        public RoleBuilder name(RoleType name) {
            this.name = name;
            return this;
        }

        public Role build() {
            Role role = new Role();
            role.setId(this.id);
            role.setName(this.name);
            return role;
        }
    }

    public enum RoleType {
        SUPER_ADMIN,
        ADMIN,
        WAREHOUSE_MANAGER,
        WAREHOUSE_STAFF,
        INVENTORY_MANAGER,
        PROCUREMENT_MANAGER,
        SALES_MANAGER,
        AUDITOR,
        VIEWER
    }
}
