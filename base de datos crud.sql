CREATE DATABASE ferreteria_db;
USE ferreteria_db;


CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    contraseña VARCHAR(100) NOT NULL,
    rol VARCHAR(20) NOT NULL
);


CREATE TABLE productos (
    id INT AUTO_INCREMENT PRIMARY KEY,	
    nombre VARCHAR(100) NOT NULL
);

CREATE USER 'admin_app'@'localhost' IDENTIFIED BY '1234';

GRANT ALL PRIVILEGES ON ferreteria_db.* TO 'admin_app'@'localhost';
FLUSH PRIVILEGES;


SELECT * FROM usuarios;
DELETE FROM usuarios;

INSERT INTO usuarios (usuario, contraseña, rol) VALUES ('admin', '1234', 'administrador');