# Atelier 04 - Control File

## 1. Localisez les emplacements des fichiers init.ora et spfile.

```sh
SQL> SHOW PARAMETER spfile;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
spfile                               string      C:\ORACLE\PRODUCT\19C\DBHOME_1
                                                 \DATABASE\SPFILEDBA.ORA
```

## 2. Donnez les différentes possibilités pour visualiser les paramètres d'initialisation d'une instance?

```sh
SQL> SHOW PARAMETERS;
```

```sh
SQL> SELECT * FROM V$PARAMETER;
SQL> SELECT * FROM V$SPPARAMETER;
SQL> SELECT * FROM V$SYSTEM_PARAMETER;
```

## 3. Affichez et notez les valeurs des variables db_name et sga_target de fichier init.ora? quelle est l'intérêt de chaque variable?

```sh
SQL> SHOW PARAMETER db_name;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
db_name                              string      DBA
```

```sh
SQL> SHOW PARAMETER sga_target;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
sga_target                           big integer 8544M
```

- `db_name`: Nom de la base de données
- `sga_target`: Taille totale de la SGA (System Global Area)

## 4. Affichez les valeurs des variables sga_target et db_name en utilisation par le serveur?

```sh
SQL> SELECT name, value FROM v$parameter WHERE name IN ('sga_target', 'db_name');

NAME
--------------------------------------------------------------------------------
VALUE
-------------------------------------------------------------------------------------------------------
sga_target
8959033344

db_name
DBA
```

## 5. Modifier la valeur de la variable sga_target soustraire 200M au niveau de la mémoire:

```sh
SQL> ALTER SYSTEM SET sga_target=8340M SCOPE=MEMORY;

System altered.
```

## 6. Affichez la valeur actuelle de la variable sga_target, que constatez-vous?

```sh
SQL> SHOW PARAMETER sga_target;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
sga_target                           big integer 8352M
```

**Constat:** La valeur a changé immédiatement sans redémarrage car `SCOPE=MEMORY` modifie l'instance active.

## 7. Redémarrer l'instance avec la commande startup force. (Si non avec les commande shutdown et stratup)

```sh
SQL> SHUTDOWN IMMEDIATE;
Database closed.
Database dismounted.
ORACLE instance shut down.
```

```sh
SQL> STARTUP FORCE;
ORACLE instance started.

Total System Global Area 8959030608 bytes
Fixed Size                 12576080 bytes
Variable Size            1476395008 bytes
Database Buffers         7449083904 bytes
Redo Buffers               20975616 bytes
Database mounted.
Database opened.
```

## 8. Affichez la valeur actuelle de la variable sga_target, que constatez-vous?

```sh
SQL> SHOW PARAMETER sga_target;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
sga_target                           big integer 8544M
```

**Constat:** La valeur est revenue à l'initiale (8544M). Les modifications `SCOPE=MEMORY` sont perdues au redémarrage.

## 9. Modifier la valeur de la variable sga_target soustraire 100M au niveau de fichier spfile:

```sh
SQL> ALTER SYSTEM SET sga_target=8340M SCOPE=SPFILE;

System altered.
```

## 10. Affichez la valeur actuelle de la variable sga_target, que constatez-vous?

```sh
SQL> SHOW PARAMETER sga_target;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
sga_target                           big integer 8544M
```

**Constat:** La valeur **n'a pas changé** dans l'immédiat. `SCOPE=SPFILE` modifie uniquement le fichier de paramètres binaire pour le _prochain_ démarrage.

## 11. Redémarrer l'instance avec la commande startup force et affichez la valeur actuelle de la variable sga_target? que constatez-vous?

```sh
SQL> SHUTDOWN IMMEDIATE;
Database closed.
Database dismounted.
ORACLE instance shut down.
```

```sh
SQL> STARTUP FORCE;
ORACLE instance started.

Total System Global Area 8757703728 bytes
Fixed Size                 12575792 bytes
Variable Size            1476395008 bytes
Database Buffers         7247757312 bytes
Redo Buffers               20975616 bytes
Database mounted.
Database opened.
```

```sh
SQL> SHOW PARAMETER sga_target;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
sga_target                           big integer 8352M
```

**Constat:** La modification est maintenant prise en compte car l'instance a lu le fichier SPFILE mis à jour lors du démarrage.

## 12. Essayez de modifier variables db_block_size au niveau de la mémoire, que constatez-vous?

```sh
SQL> ALTER SYSTEM SET db_block_size = 4096 SCOPE=MEMORY;
ALTER SYSTEM SET db_block_size = 4096 SCOPE=MEMORY
                 *
ERROR at line 1:
ORA-02095: specified initialization parameter cannot be modified
```

**Constat:** Erreur `ORA-02095`. `db_block_size` est un paramètre **statique** qui ne peut pas être modifié dynamiquement pendant que l'instance tourne. Il nécessite une recréation de la base.

## 13. Localisez l'emplacement de fichier spfile?

```sh
SQL> SHOW PARAMETER spfile;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
spfile                               string      C:\ORACLE\PRODUCT\19C\DBHOME_1
                                                 \DATABASE\SPFILEDBA.ORA
```

## 14. Affichez les emplacements des fichiers de contrôle de votre base de données? et notez le nombre de fichiers de contrôle:

```sh
SQL> SHOW PARAMETER control_files;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
control_files                        string      C:\ORACLE\APP\RABRAGHIB\ORADAT
                                                 A\DBA\CONTROLFILE\O1_MF_NGSTRS
                                                 CM_.CTL, C:\ORACLE\APP\RABRAGH
                                                 IB\FAST_RECOVERY_AREA\DBA\CONT
                                                 ROLFILE\O1_MF_NGSTRSCT_.CTL
```

**Nombre de fichiers:** 2 fichiers de contrôle sont actuellement utilisés.

## 15. Sauvegardez votre fichier de contrôle en trace puis vérifiez le contenu du fichier crée?

```sh
SQL> ALTER DATABASE BACKUP CONTROLFILE TO TRACE AS 'D:\GitHub\Study\S7\DBA\backup\atelier-04.sql';

Database altered.
```

```sh
C:\Users\rabraghib> ls D:/GitHub/Study/S7/DBA/backup/atelier-04.sql
```

**Contenu:** Le fichier trace contient le script SQL complet permettant de **recréer** le fichier de contrôle (CREATE CONTROLFILE) en cas de perte.

## 16. Multiplexez les fichiers de contrôle de votre base de données avec la méthode spfile? puis vérifiez le résultat?

```sh
C:\Users\rabraghib> cp ./ORADATA/DBA/CONTROLFILE/O1_MF_NGSTRSCM_.CTL D:/GitHub/Study/S7/DBA/backup/atelier-04.ctl
```

```sh
SQL> ALTER SYSTEM SET control_files =
  2  'C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\CONTROLFILE\O1_MF_NGSTRSCM_.CTL',
  3  'C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\CONTROLFILE\O1_MF_NGSTRSCT_.CTL',
  4  'D:\GitHub\Study\S7\DBA\backup\atelier-04.ctl'
  5  SCOPE=SPFILE;

System altered.
```

```sh
SQL> SHUTDOWN NORMAL;
Database closed.
Database dismounted.
ORACLE instance shut down.
```

```sh
SQL> STARTUP;
ORACLE instance started.

Total System Global Area 8757703728 bytes
Fixed Size                 12575792 bytes
Variable Size            1476395008 bytes
Database Buffers         7247757312 bytes
Redo Buffers               20975616 bytes
Database mounted.
Database opened.
```

```sh
SQL> SHOW PARAMETERS control_files;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
control_files                        string      C:\ORACLE\APP\RABRAGHIB\ORADAT
                                                 A\DBA\CONTROLFILE\O1_MF_NGSTRS
                                                 CM_.CTL, C:\ORACLE\APP\RABRAGH
                                                 IB\FAST_RECOVERY_AREA\DBA\CONT
                                                 ROLFILE\O1_MF_NGSTRSCT_.CTL, D
                                                 :\GITHUB\STUDY\S7\DBA\BACKUP\A
                                                 TELIER-04.CTL
```
