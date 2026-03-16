-- ============================================================
-- Script SQL - Création de la base de données
-- Baouly's Hospital | MySQL (XAMPP)
-- Exécuter dans phpMyAdmin ou MySQL CLI
-- ============================================================

-- Créer la base de données
CREATE DATABASE IF NOT EXISTS hopital_baouly
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

-- Utiliser la base
USE hopital_baouly;

-- Confirmation
SELECT 'Base de données hopital_baouly créée avec succès !' AS message;
