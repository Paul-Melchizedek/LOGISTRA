package com.logistra.auth.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.util.List;

public class AuthDtos {

    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    public static class LoginRequest {
        private String email;
        private String username;
        private String password;

        public String getEmail() {
            return email;
        }

        public void setEmail(String email) {
            this.email = email;
        }

        public String getUsername() {
            return username;
        }

        public void setUsername(String username) {
            this.username = username;
        }

        public String getPassword() {
            return password;
        }

        public void setPassword(String password) {
            this.password = password;
        }

        public String getIdentifier() {
            if (email != null && !email.trim().isEmpty()) {
                return email;
            }
            return username;
        }
    }

    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
    public static class RegisterRequest {
        private String email;
        private String username;
        private String password;
        private String firstName;
        private String lastName;
        private String role; // Optional, defaults to VIEWER or STAFF based on logic

        public String getEmail() {
            return email;
        }

        public void setEmail(String email) {
            this.email = email;
        }

        public String getUsername() {
            return username;
        }

        public void setUsername(String username) {
            this.username = username;
        }

        public String getPassword() {
            return password;
        }

        public void setPassword(String password) {
            this.password = password;
        }

        public String getFirstName() {
            return firstName;
        }

        public void setFirstName(String firstName) {
            this.firstName = firstName;
        }

        public String getLastName() {
            return lastName;
        }

        public void setLastName(String lastName) {
            this.lastName = lastName;
        }

        public String getRole() {
            return role;
        }

        public void setRole(String role) {
            this.role = role;
        }

        public static RegisterRequestBuilder builder() {
            return new RegisterRequestBuilder();
        }

        public static class RegisterRequestBuilder {
            private String email;
            private String username;
            private String password;
            private String firstName;
            private String lastName;
            private String role;

            public RegisterRequestBuilder email(String email) {
                this.email = email;
                return this;
            }

            public RegisterRequestBuilder username(String username) {
                this.username = username;
                return this;
            }

            public RegisterRequestBuilder password(String password) {
                this.password = password;
                return this;
            }

            public RegisterRequestBuilder firstName(String firstName) {
                this.firstName = firstName;
                return this;
            }

            public RegisterRequestBuilder lastName(String lastName) {
                this.lastName = lastName;
                return this;
            }

            public RegisterRequestBuilder role(String role) {
                this.role = role;
                return this;
            }

            public RegisterRequest build() {
                RegisterRequest req = new RegisterRequest();
                req.setEmail(this.email);
                req.setUsername(this.username);
                req.setPassword(this.password);
                req.setFirstName(this.firstName);
                req.setLastName(this.lastName);
                req.setRole(this.role);
                return req;
            }
        }
    }

    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
    public static class AuthResponse {
        private String token;
        private Long userId;
        private String username;
        private String email;
        private List<String> roles;

        public String getToken() {
            return token;
        }

        public void setToken(String token) {
            this.token = token;
        }

        public Long getUserId() {
            return userId;
        }

        public void setUserId(Long userId) {
            this.userId = userId;
        }

        public String getUsername() {
            return username;
        }

        public void setUsername(String username) {
            this.username = username;
        }

        public String getEmail() {
            return email;
        }

        public void setEmail(String email) {
            this.email = email;
        }

        public List<String> getRoles() {
            return roles;
        }

        public void setRoles(List<String> roles) {
            this.roles = roles;
        }

        public static AuthResponseBuilder builder() {
            return new AuthResponseBuilder();
        }

        public static class AuthResponseBuilder {
            private String token;
            private Long userId;
            private String username;
            private String email;
            private List<String> roles;

            public AuthResponseBuilder token(String token) {
                this.token = token;
                return this;
            }

            public AuthResponseBuilder userId(Long userId) {
                this.userId = userId;
                return this;
            }

            public AuthResponseBuilder username(String username) {
                this.username = username;
                return this;
            }

            public AuthResponseBuilder email(String email) {
                this.email = email;
                return this;
            }

            public AuthResponseBuilder roles(List<String> roles) {
                this.roles = roles;
                return this;
            }

            public AuthResponse build() {
                AuthResponse res = new AuthResponse();
                res.setToken(this.token);
                res.setUserId(this.userId);
                res.setUsername(this.username);
                res.setEmail(this.email);
                res.setRoles(this.roles);
                return res;
            }
        }
    }
}
