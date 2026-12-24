-- Структура базы данных компании «Атлас».
-- Скрипт database/seed.py выполняет этот файл и заполняет таблицы данными.

CREATE TABLE departments (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE offices (
    id        INTEGER PRIMARY KEY,
    city      TEXT NOT NULL UNIQUE,
    address   TEXT NOT NULL,
    latitude  REAL NOT NULL,
    longitude REAL NOT NULL
);

CREATE TABLE employees (
    id            INTEGER PRIMARY KEY,
    full_name     TEXT NOT NULL,
    department_id INTEGER NOT NULL REFERENCES departments (id),
    office_id     INTEGER NOT NULL REFERENCES offices (id),
    position      TEXT NOT NULL,
    email         TEXT NOT NULL UNIQUE,
    work_phone    TEXT NOT NULL,
    hired_on      TEXT NOT NULL
);
