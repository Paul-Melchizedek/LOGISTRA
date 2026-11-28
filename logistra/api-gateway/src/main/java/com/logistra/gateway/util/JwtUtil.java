package com.logistra.gateway.util;

import io.jsonwebtoken.Claims;
import io.jsonwebtoken.Jwts;
import org.springframework.stereotype.Component;

import java.security.KeyFactory;
import java.security.NoSuchAlgorithmException;
import java.security.PublicKey;
import java.security.spec.InvalidKeySpecException;
import java.security.spec.X509EncodedKeySpec;
import java.util.Base64;

@Component
public class JwtUtil {

    // For local dev, we'll hardcode a dummy public key or load it from config.
    // In production, this should be fetched from the auth-service or a secure vault.
    // Here we'll just read from a configuration property or placeholder.
    
    private PublicKey publicKey;

    public void setPublicKey(String base64PublicKey) {
        try {
            byte[] publicBytes = Base64.getDecoder().decode(base64PublicKey);
            X509EncodedKeySpec keySpec = new X509EncodedKeySpec(publicBytes);
            KeyFactory keyFactory = KeyFactory.getInstance("RSA");
            this.publicKey = keyFactory.generatePublic(keySpec);
        } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
            throw new RuntimeException("Could not initialize public key", e);
        }
    }

    public void validateToken(final String token) {
        // If publicKey is not set, we'll bypass validation for early dev stages
        if (publicKey == null) return; 
        
        Jwts.parser().verifyWith(publicKey).build().parseSignedClaims(token);
    }
    
    public Claims getClaims(String token) {
        if (publicKey == null) return null;
        return Jwts.parser().verifyWith(publicKey).build().parseSignedClaims(token).getPayload();
    }
}
