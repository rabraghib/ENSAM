# System Design — Notes du tableau

> `[?]` indique une lecture incertaine. Les mentions barrées le sont aussi sur le tableau.

## Tableau de gauche

### Clients, routage et répartition de charge

```mermaid
flowchart LR
    U["Clients / Users"] -->|Web services| LB["LB"]
    LB -->|30 %| A["S1"]
    LB -->|30 %| B["S2"]
    LB -->|40 %| C["S3"]
```

| Repère            | Annotations                                        |
| ----------------- | -------------------------------------------------- |
| User              | 5 fois ? · 6 → ✗                                   |
| LB                | Decision Service · Gateway · Routing               |
| Serveurs          | S1 supplémentaire au-dessus de S1 · ~~S3~~ sous S3 |
| Sous les serveurs | D.S                                                |

### Web services

| N°  | Technologie           | Format indiqué |
| --- | --------------------- | -------------- |
| 1   | SOAP                  | XML            |
| 2   | REST                  | XML, JSON      |
| 3   | **GraphQL** (encadré) | JSON           |
| 4   | gRPC                  | —              |

## Tableau de droite

### Formats et tailles

| Format   | Taille lue |
| -------- | ---------- |
| XML      | 200 M [?]  |
| JSON     | [?]        |
| Protobuf | 6 M [?]    |

### Services et cache

```mermaid
flowchart TD
    P["Product"] --> C["Cache"]
    U["Customer"] <-.-> A["Card [?]"]
    P --> S["Stock"]
    S --- R["Product"]
```

**Annotation sous Stock** — OpenFeign [?]

### Accès aux données

**Web → Service → DAO**

```sql
SELECT * FROM Product
WHERE id = ?
```

### Bases de données, Kafka et log

```mermaid
flowchart LR
    A["BD1 [?]"] --- K["Kafka"]
    K --> L["Log [?]"]
    B["DB1.2 [?]"] --> L
    C["DB1.3 [?]"] --> L
```

**Backup** — offline [?]
