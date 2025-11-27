-- script.sql
CREATE DATABASE IF NOT EXISTS empresa_db;
USE empresa_db;

CREATE TABLE departamentos (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(60) NOT NULL UNIQUE
);

CREATE TABLE cargos (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(60) NOT NULL UNIQUE,
    id_departamento_fk BIGINT NOT NULL,
    FOREIGN KEY (id_departamento_fk) REFERENCES departamentos(id)
);

CREATE TABLE enderecos (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    bairro VARCHAR(255) NOT NULL,
    cep VARCHAR(9) NOT NULL,
    cidade VARCHAR(255) NOT NULL,
    complemento VARCHAR(255),
    logradouro VARCHAR(255) NOT NULL,
    numero INT NOT NULL,
    uf VARCHAR(2) NOT NULL
);

CREATE TABLE funcionarios (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    data_entrada DATE NOT NULL,
    data_saida DATE,
    nome VARCHAR(255) NOT NULL UNIQUE, -- Considere remover UNIQUE se nomes duplicados forem permitidos
    salario NUMERIC(7,2) NOT NULL DEFAULT 0.00,
    cargo_id_fk BIGINT NOT NULL,
    endereco_id_fk BIGINT,
    departamento_id_fk BIGINT, -- Adicionando a coluna
    FOREIGN KEY (cargo_id_fk) REFERENCES cargos(id),
    FOREIGN KEY (endereco_id_fk) REFERENCES enderecos(id),
    FOREIGN KEY (departamento_id_fk) REFERENCES departamentos(id) -- Adicionando a FK
);