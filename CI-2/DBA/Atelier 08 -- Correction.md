# Atelier 08 - RMAN

## 1. Vérifier que l'instance de la base de données est démarrée, se connecter à la base de données en tant que sys et vérifier le nom de la base de données, et notez le nom de l'instance:

```sh
C:\Users\rabraghib> sqlplus / as sysdba
```

```sh
SQL> SELECT instance_name FROM v$instance;

INSTANCE_NAME
----------------
dba
```

```sh
SQL> SELECT name FROM v$database;

NAME
---------
DBA
```

## 2. Afficher l'état d'archivage de votre base de données:

```sh
SQL> SELECT LOG_MODE FROM V$DATABASE;

LOG_MODE
------------
NOARCHIVELOG
```

## 3. Vérifiez que votre base de données est dans l'état Archivelog. Sinon veuillez la rendre Archivelog.

```sh
SQL> SHUTDOWN IMMEDIATE;
Database closed.
Database dismounted.
ORACLE instance shut down.
```

```sh
SQL> STARTUP MOUNT;
ORACLE instance started.

Total System Global Area 8757703728 bytes
Fixed Size                 12575792 bytes
Variable Size            1543503872 bytes
Database Buffers         7180648448 bytes
Redo Buffers               20975616 bytes
Database mounted.
```

```sh
SQL> ALTER DATABASE ARCHIVELOG;

Database altered.
```

```sh
SQL> ALTER DATABASE OPEN;

Database altered.
```

## 4. A partir la ligne des commandes, lancer la console Rman à la base de données en mode de fichier de contrôle et notez le nom de la base de données

```sh
C:\Users\rabraghib> rman target /

Recovery Manager: Release 19.0.0.0.0 - Production on Mon Nov 3 09:34:31 2025
Version 19.3.0.0.0

Copyright (c) 1982, 2019, Oracle and/or its affiliates. All rights reserved.

connected to target database: DBA (DBID=1673628265)
```

## 5. Affichez tous les paramètres de configuration de Rman.

```sh
RMAN> SHOW ALL;
using target database control file instead of recovery catalog
RMAN configuration parameters for database with db_unique_name DBA are:
CONFIGURE RETENTION POLICY TO REDUNDANCY 1; # default
CONFIGURE BACKUP OPTIMIZATION OFF; # default
CONFIGURE DEFAULT DEVICE TYPE TO DISK; # default
CONFIGURE CONTROLFILE AUTOBACKUP ON; # default
CONFIGURE CONTROLFILE AUTOBACKUP FORMAT FOR DEVICE TYPE DISK TO '%F'; # default
CONFIGURE DEVICE TYPE DISK PARALLELISM 1 BACKUP TYPE TO BACKUPSET; # default
CONFIGURE DATAFILE BACKUP COPIES FOR DEVICE TYPE DISK TO 1; # default
CONFIGURE ARCHIVELOG BACKUP COPIES FOR DEVICE TYPE DISK TO 1; # default
CONFIGURE MAXSETSIZE TO UNLIMITED; # default
CONFIGURE ENCRYPTION FOR DATABASE OFF; # default
CONFIGURE ENCRYPTION ALGORITHM 'AES128'; # default
CONFIGURE COMPRESSION ALGORITHM 'BASIC' AS OF RELEASE 'DEFAULT' OPTIMIZE FOR LOAD TRUE ; # default
CONFIGURE RMAN OUTPUT TO KEEP FOR 7 DAYS; # default
CONFIGURE ARCHIVELOG DELETION POLICY TO NONE; # default
CONFIGURE SNAPSHOT CONTROLFILE NAME TO 'C:\ORACLE\PRODUCT\19C\DBHOME_1\DATABASE\SNCFDBA.ORA'; # default
```

## 6. Interpréter les configurations des variables suivantes:

- **a. Sauvegarde de fichier de contrôle:** `ON` (Activée automatiquement).
- **b. La sauvegarde sur disk ou sur une bande:** `DEVICE TYPE DISK` (Sauvegarde sur disque dur).
- **c. Le nombre de copies:** `COPIES ... TO 1` (Une seule copie générée par sauvegarde).
- **d. Le type de sauvegarde:** `BACKUP TYPE TO BACKUPSET` (Format propriétaire RMAN compressé, pas une copie image par défaut).

## 7. Afficher les sauvegardes existantes

```sh
RMAN> list backup summary;
specification does not match any backup in the repository
```

## 8. Afficher les sauvegardes obsolètes

```sh
RMAN> report obsolete;
RMAN retention policy will be applied to the command
RMAN retention policy is set to redundancy 1
no obsolete backups found
```

## 9. Sauvegarder toute la base de données avec les fichiers d'archivages

```sh
RMAN> backup database plus archivelog;

Starting backup at 03-NOV-25
current log archived
allocated channel: ORA_DISK_1
channel ORA_DISK_1: SID=125 device type=DISK
channel ORA_DISK_1: starting archived log backup set
channel ORA_DISK_1: specifying archived log(s) in backup set
input archived log thread=1 sequence=5 RECID=1 STAMP=1216200963
channel ORA_DISK_1: starting piece 1 at 03-NOV-25
channel ORA_DISK_1: finished piece 1 at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_ANNNN_TAG20251103T093603_NJJTCMDJ_.BKP tag=TAG20251103T093603 comment=NONE
channel ORA_DISK_1: backup set complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting backup at 03-NOV-25
using channel ORA_DISK_1
channel ORA_DISK_1: starting full datafile backup set
channel ORA_DISK_1: specifying datafile(s) in backup set
input datafile file number=00001 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NGSRCQ0P_.DBF
input datafile file number=00003 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NGSTNF1M_.DBF
input datafile file number=00004 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NGSTO6B3_.DBF
input datafile file number=00007 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NGSTO7HJ_.DBF
channel ORA_DISK_1: starting piece 1 at 03-NOV-25
channel ORA_DISK_1: finished piece 1 at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_NNNDF_TAG20251103T093604_NJJTCNLG_.BKP tag=TAG20251103T093604 comment=NONE
channel ORA_DISK_1: backup set complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting backup at 03-NOV-25
current log archived
using channel ORA_DISK_1
channel ORA_DISK_1: starting archived log backup set
channel ORA_DISK_1: specifying archived log(s) in backup set
input archived log thread=1 sequence=6 RECID=2 STAMP=1216200965
channel ORA_DISK_1: starting piece 1 at 03-NOV-25
channel ORA_DISK_1: finished piece 1 at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_ANNNN_TAG20251103T093605_NJJTCOP4_.BKP tag=TAG20251103T093605 comment=NONE
channel ORA_DISK_1: backup set complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting Control File and SPFILE Autobackup at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216200966_NJJTCPT6_.BKP comment=NONE
Finished Control File and SPFILE Autobackup at 03-NOV-25
```

## 10. Afficher les sauvegardes existantes et notez le résultat en général

```sh
RMAN> list backup summary;

List of Backups
===============
Key     TY LV S Device Type Completion Time #Pieces #Copies Compressed Tag
------- -- -- - ----------- --------------- ------- ------- ---------- ---
1       B  A  A DISK        03-NOV-25       1       1       NO         TAG20251103T093603
2       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T093604
3       B  A  A DISK        03-NOV-25       1       1       NO         TAG20251103T093605
4       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T093606
```

## 11. Afficher les tablespaces de la base de données ORCL via Rman

```sh
RMAN> report schema;
Report of database schema for database with db_unique_name DBA

List of Permanent Datafiles
===========================
File Size(MB) Tablespace           RB segs Datafile Name
---- -------- -------------------- ------- ------------------------
1    900      SYSTEM               YES     C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NGSRCQ0P_.DBF
3    570      SYSAUX               NO      C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NGSTNF1M_.DBF
4    60       UNDOTBS1             YES     C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NGSTO6B3_.DBF
7    6        USERS                NO      C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NGSTO7HJ_.DBF

List of Temporary Files
=======================
File Size(MB) Tablespace           Maxsize(MB) Tempfile Name
---- -------- -------------------- ----------- --------------------
1    32       TEMP                 32767       C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_TEMP_NGSTS15M_.TMP
```

## 12. En se basant sur le code des fichiers dbf, sauvegarder un fichier comme une copié

```sh
RMAN> backup as copy datafile 7;
Starting backup at 03-NOV-25
using channel ORA_DISK_1
channel ORA_DISK_1: starting datafile copy
input datafile file number=00007 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NGSTO7HJ_.DBF
output file name=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\DATAFILE\O1_MF_USERS_NJJTKD9B_.DBF tag=TAG20251103T093908 RECID=1 STAMP=1216201148
channel ORA_DISK_1: datafile copy complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting Control File and SPFILE Autobackup at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216201149_NJJTKFDP_.BKP comment=NONE
Finished Control File and SPFILE Autobackup at 03-NOV-25
```

## 13. En se basant sur les noms des tablespaces, sauvegarder un tablespace comme une copié

```sh
RMAN> backup as copy tablespace USERS;
Starting backup at 03-NOV-25
using channel ORA_DISK_1
channel ORA_DISK_1: starting datafile copy
input datafile file number=00007 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NGSTO7HJ_.DBF
output file name=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\DATAFILE\O1_MF_USERS_NJJTOKYT_.DBF tag=TAG20251103T094121 RECID=2 STAMP=1216201282
channel ORA_DISK_1: datafile copy complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting Control File and SPFILE Autobackup at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216201283_NJJTOM2Z_.BKP comment=NONE
Finished Control File and SPFILE Autobackup at 03-NOV-25
```

## 14. Afficher les sauvegardes existantes et notez le résultat en général, que constatez-vous ?

```sh
RMAN> list backup summary;

List of Backups
===============
Key     TY LV S Device Type Completion Time #Pieces #Copies Compressed Tag
------- -- -- - ----------- --------------- ------- ------- ---------- ---
1       B  A  A DISK        03-NOV-25       1       1       NO         TAG20251103T093603
2       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T093604
3       B  A  A DISK        03-NOV-25       1       1       NO         TAG20251103T093605
4       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T093606
5       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T093909
6       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T094123
```

**Constat:** La liste affiche les sauvegardes complètes (Level F), les archives logs (Level A) et les Copies Images (Datafile Copy) créées manuellement aux étapes 12 et 13.

## 15. Changer le nombre des copiés à sauvegarder à 2 et vérifier le résultat:

```sh
RMAN> CONFIGURE RETENTION POLICY TO REDUNDANCY 2;
new RMAN configuration parameters:
CONFIGURE RETENTION POLICY TO REDUNDANCY 2;
new RMAN configuration parameters are successfully stored
```

## 16. Changer le mode sauvegarde de fichier de contrôle automatique avec chaque sauvegarde et vérifier le résultat:

```sh
RMAN> SHOW CONTROLFILE AUTOBACKUP;
RMAN configuration parameters for database with db_unique_name DBA are:
CONFIGURE CONTROLFILE AUTOBACKUP ON; # default
```

**Constat:** La fonctionnalité est bien activée (`ON`). Chaque sauvegarde de données déclenchera une sauvegarde automatique du fichier de contrôle.

## 17. Sauvegarder toute la base de données avec les fichiers d'archivages

```sh
RMAN> backup database plus archivelog;

Starting backup at 03-NOV-25
current log archived
using channel ORA_DISK_1
channel ORA_DISK_1: starting archived log backup set
channel ORA_DISK_1: specifying archived log(s) in backup set
input archived log thread=1 sequence=5 RECID=1 STAMP=1216200963
input archived log thread=1 sequence=6 RECID=2 STAMP=1216200965
input archived log thread=1 sequence=7 RECID=3 STAMP=1216202575
channel ORA_DISK_1: starting piece 1 at 03-NOV-25
channel ORA_DISK_1: finished piece 1 at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_ANNNN_TAG20251103T100255_NJJVY00L_.BKP tag=TAG20251103T100255 comment=NONE
channel ORA_DISK_1: backup set complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting backup at 03-NOV-25
using channel ORA_DISK_1
channel ORA_DISK_1: starting full datafile backup set
channel ORA_DISK_1: specifying datafile(s) in backup set
input datafile file number=00001 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NGSRCQ0P_.DBF
input datafile file number=00003 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NGSTNF1M_.DBF
input datafile file number=00004 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NGSTO6B3_.DBF
input datafile file number=00007 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NGSTO7HJ_.DBF
channel ORA_DISK_1: starting piece 1 at 03-NOV-25
channel ORA_DISK_1: finished piece 1 at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_NNNDF_TAG20251103T100257_NJJVY164_.BKP tag=TAG20251103T100257 comment=NONE
channel ORA_DISK_1: backup set complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting backup at 03-NOV-25
current log archived
using channel ORA_DISK_1
channel ORA_DISK_1: starting archived log backup set
channel ORA_DISK_1: specifying archived log(s) in backup set
input archived log thread=1 sequence=8 RECID=4 STAMP=1216202578
channel ORA_DISK_1: starting piece 1 at 03-NOV-25
channel ORA_DISK_1: finished piece 1 at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_ANNNN_TAG20251103T100258_NJJVY29C_.BKP tag=TAG20251103T100258 comment=NONE
channel ORA_DISK_1: backup set complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting Control File and SPFILE Autobackup at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216202579_NJJVY3F7_.BKP comment=NONE
Finished Control File and SPFILE Autobackup at 03-NOV-25
```

## 19. Afficher les sauvegardes obsolètes, que constatez-vous?

```sh
RMAN> report obsolete;
RMAN retention policy will be applied to the command
RMAN retention policy is set to redundancy 2
Report of obsolete backups and copies
Type                 Key    Completion Time    Filename/Handle
-------------------- ------ ------------------ --------------------
Archive Log          1      03-NOV-25          C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ARCHIVELOG\2025_11_03\O1_MF_1_5_NJJTCM3X_.ARC
Backup Set           1      03-NOV-25
  Backup Piece       1      03-NOV-25          C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_ANNNN_TAG20251103T093603_NJJTCMDJ_.BKP
Datafile Copy        1      03-NOV-25          C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\DATAFILE\O1_MF_USERS_NJJTKD9B_.DBF
Backup Set           4      03-NOV-25
  Backup Piece       4      03-NOV-25          C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216200966_NJJTCPT6_.BKP
Backup Set           5      03-NOV-25
  Backup Piece       5      03-NOV-25          C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216201149_NJJTKFDP_.BKP
```

**Constat:** RMAN identifie les sauvegardes qui ne respectent plus la nouvelle politique de rétention (`Redundancy 2`). Les anciennes sauvegardes excédentaires sont marquées comme obsolètes et peuvent être supprimées.

## 20. Se connecter à la base de données par défaut en tant que SYS et notez le nom de l'instance:

```sh
C:\Users\rabraghib> sqlplus / as sysdba
```

```sh
SQL> SELECT instance_name FROM v$instance;

INSTANCE_NAME
----------------
dba
```

## 21. Ouvrir une console SQLPLus en tant que SYS et afficher le DBID et le nom de la base de données à partir la vue v database;

```sh
SQL> SELECT DBID, NAME FROM v$database;

      DBID NAME
---------- ---------
1673628265 DBA
```

## 22. Affichez l'emplacement des fichiers de contrôle et notez les chemins.

```sh
SQL> SHOW PARAMETERS  CONTROL_FILES;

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

## 23. Lancer la console Rman sur la base de données en mode de fichier de contrôle

```sh
C:\Users\rabraghib> rman target /
```

## 24. Notez la valeur de DBID affichée dans la console Rman:

DBID=1673628265

## 25. Vérifier que la sauvegarde de fichier de contrôle est automatique si non veuillez la rendre automatique et vérifier le résultat avec la commande show all;

```sh
RMAN> SHOW CONTROLFILE AUTOBACKUP;

using target database control file instead of recovery catalog
RMAN configuration parameters for database with db_unique_name DBA are:
CONFIGURE CONTROLFILE AUTOBACKUP ON; # default
```

## 26. Sauvegarder toute la base de données avec les fichiers d'archivages avec le tag 'full1'

```sh
RMAN> backup database plus archivelog TAG="full1";

Starting backup at 03-NOV-25
current log archived
using channel ORA_DISK_1
channel ORA_DISK_1: starting archived log backup set
channel ORA_DISK_1: specifying archived log(s) in backup set
input archived log thread=1 sequence=5 RECID=1 STAMP=1216200963
input archived log thread=1 sequence=6 RECID=2 STAMP=1216200965
input archived log thread=1 sequence=7 RECID=3 STAMP=1216202575
input archived log thread=1 sequence=8 RECID=4 STAMP=1216202578
input archived log thread=1 sequence=9 RECID=5 STAMP=1216203265
channel ORA_DISK_1: starting piece 1 at 03-NOV-25
channel ORA_DISK_1: finished piece 1 at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_ANNNN_FULL1_NJJWMKPW_.BKP tag=FULL1 comment=NONE
channel ORA_DISK_1: backup set complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting backup at 03-NOV-25
using channel ORA_DISK_1
channel ORA_DISK_1: starting full datafile backup set
channel ORA_DISK_1: specifying datafile(s) in backup set
input datafile file number=00001 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NGSRCQ0P_.DBF
input datafile file number=00003 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NGSTNF1M_.DBF
input datafile file number=00004 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NGSTO6B3_.DBF
input datafile file number=00007 name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NGSTO7HJ_.DBF
channel ORA_DISK_1: starting piece 1 at 03-NOV-25
channel ORA_DISK_1: finished piece 1 at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_NNNDF_TAG20251103T101426_NJJWMLVZ_.BKP tag=TAG20251103T101426 comment=NONE
channel ORA_DISK_1: backup set complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting backup at 03-NOV-25
current log archived
using channel ORA_DISK_1
channel ORA_DISK_1: starting archived log backup set
channel ORA_DISK_1: specifying archived log(s) in backup set
input archived log thread=1 sequence=10 RECID=6 STAMP=1216203267
channel ORA_DISK_1: starting piece 1 at 03-NOV-25
channel ORA_DISK_1: finished piece 1 at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\BACKUPSET\2025_11_03\O1_MF_ANNNN_FULL1_NJJWMN0O_.BKP tag=FULL1 comment=NONE
channel ORA_DISK_1: backup set complete, elapsed time: 00:00:01
Finished backup at 03-NOV-25

Starting Control File and SPFILE Autobackup at 03-NOV-25
piece handle=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216203269_NJJWMO4N_.BKP comment=NONE
Finished Control File and SPFILE Autobackup at 03-NOV-25
```

## 27. Affichez la liste des sauvegardes et localisez la sauvegarde tag 'full1'.

```sh
RMAN> list backup summary;

List of Backups
===============
Key     TY LV S Device Type Completion Time #Pieces #Copies Compressed Tag
------- -- -- - ----------- --------------- ------- ------- ---------- ---
1       B  A  A DISK        03-NOV-25       1       1       NO         TAG20251103T093603
2       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T093604
3       B  A  A DISK        03-NOV-25       1       1       NO         TAG20251103T093605
4       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T093606
5       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T093909
6       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T094123
7       B  A  A DISK        03-NOV-25       1       1       NO         TAG20251103T100255
8       B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T100257
9       B  A  A DISK        03-NOV-25       1       1       NO         TAG20251103T100258
10      B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T100259
11      B  A  A DISK        03-NOV-25       1       1       NO         FULL1
12      B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T101426
13      B  A  A DISK        03-NOV-25       1       1       NO         FULL1
14      B  F  A DISK        03-NOV-25       1       1       NO         TAG20251103T101429
```

## 28. Arrêter la base de données depuis Rman dans le mode immédiat.

```sh
RMAN> SHUTDOWN IMMEDIATE;
database closed
database dismounted
Oracle instance shut down
```

## 29. Supprimer physiquement un fichier de contrôle.

```sh
C:\Users\rabraghib> rm C:/ORACLE/APP/RABRAGHIB/ORADATA/DBA/CONTROLFILE/O1_MF_NGSTRSCM_.CTL
```

## 30. Essayer de démarrer la base de données depuis Rman, que constatez-vous ?

```sh
RMAN> STARTUP;
connected to target database (not started)
Oracle instance started
RMAN-00571: ===========================================================
RMAN-00569: =============== ERROR MESSAGE STACK FOLLOWS ===============
RMAN-00571: ===========================================================
RMAN-03002: failure of startup command at 11/03/2025 10:20:24
ORA-00205: error in identifying control file, check alert log for more info
```

**Constat:** Le démarrage échoue (`ORA-00205`) car le fichier de contrôle est physiquement introuvable/manquant.

## 31. Démarrer la base de données en mode Nomount forcé

```sh
RMAN> STARTUP FORCE NOMOUNT;
Oracle instance started

Total System Global Area    8757703728 bytes

Fixed Size                    12575792 bytes
Variable Size               1543503872 bytes
Database Buffers            7180648448 bytes
Redo Buffers                  20975616 bytes
```

## 32. Restaurez le fichier de contrôle depuis l'autobackup:

```sh
RMAN> RESTORE CONTROLFILE FROM AUTOBACKUP;
Starting restore at 03-NOV-25
allocated channel: ORA_DISK_1
channel ORA_DISK_1: SID=491 device type=DISK

recovery area destination: C:\Oracle\app\rabraghib\fast_recovery_area
database name (or database unique name) used for search: DBA
channel ORA_DISK_1: AUTOBACKUP C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216203269_NJJWMO4N_.BKP found in the recovery area
channel ORA_DISK_1: looking for AUTOBACKUP on day: 20251103
channel ORA_DISK_1: restoring control file from AUTOBACKUP C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216203269_NJJWMO4N_.BKP
channel ORA_DISK_1: control file restore from AUTOBACKUP complete
output file name=C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\CONTROLFILE\O1_MF_NGSTRSCM_.CTL
output file name=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\CONTROLFILE\O1_MF_NGSTRSCT_.CTL
output file name=D:\GITHUB\STUDY\S7\DBA\BACKUP\ATELIER-04.CTL
Finished restore at 03-NOV-25
```

## 33. Change l'état de la base de données vers le mode mount, que constatez-vous?

```sh
RMAN> ALTER DATABASE MOUNT;
released channel: ORA_DISK_1
Statement processed
```

**Constat:** La base passe en mode `MOUNT` avec succès car le fichier de contrôle a été restauré correctement.

## 34. Essayer d'ouvrir la base de données dans le mode open, que constatez-vous?

```sh
RMAN> ALTER DATABASE OPEN;
RMAN-00571: ===========================================================
RMAN-00569: =============== ERROR MESSAGE STACK FOLLOWS ===============
RMAN-00571: ===========================================================
RMAN-03002: failure of sql statement command at 11/03/2025 10:25:18
ORA-01589: must use RESETLOGS or NORESETLOGS option for database open
```

**Constat:** Échec de l'ouverture (`ORA-01589`). Puisque le fichier de contrôle a été restauré (il est "plus vieux" que la base), Oracle exige une ouverture avec réinitialisation des logs (`RESETLOGS`).

## 35. Essayer d'ouvrir la base de données dans le mode open en Initialisant les fichiers de journal que constatez-vous?

```sh
RMAN> ALTER DATABASE OPEN RESETLOGS;
RMAN-00571: ===========================================================
RMAN-00569: =============== ERROR MESSAGE STACK FOLLOWS ===============
RMAN-00571: ===========================================================
RMAN-03002: failure of sql statement command at 11/03/2025 10:25:28
ORA-01152: file 1 was not restored from a sufficiently old backup
ORA-01110: data file 1: 'C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NGSRCQ0P_.DBF'
```

**Constat:** Les fichiers de données sont incohérents avec le fichier de contrôle restauré. Il manque des transactions (archives logs) qui doivent être appliquées via une commande `RECOVER`.

## 36. Lancez le recouvrement de la base de données.

```sh
RMAN> RECOVER DATABASE;
Starting recover at 03-NOV-25
Starting implicit crosscheck backup at 03-NOV-25
allocated channel: ORA_DISK_1
channel ORA_DISK_1: SID=247 device type=DISK
Crosschecked 13 objects
Finished implicit crosscheck backup at 03-NOV-25

Starting implicit crosscheck copy at 03-NOV-25
using channel ORA_DISK_1
Crosschecked 2 objects
Finished implicit crosscheck copy at 03-NOV-25

searching for all files in the recovery area
cataloging files...
cataloging done

List of Cataloged Files
=======================
File Name: C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ARCHIVELOG\2025_10_13\O1_MF_1_4_NGSG7T7G_.ARC
File Name: C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ARCHIVELOG\2025_10_13\O1_MF_1_5_NGSGWCBN_.ARC
File Name: C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ARCHIVELOG\2025_10_13\O1_MF_1_6_NGSPTZHF_.ARC
File Name: C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\AUTOBACKUP\2025_11_03\O1_MF_S_1216203269_NJJWMO4N_.BKP

using channel ORA_DISK_1

starting media recovery

archived log for thread 1 with sequence 11 is already on disk as file C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_2_NGSTRXRV_.LOG
archived log file name=C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_2_NGSTRXRV_.LOG thread=1 sequence=11
media recovery complete, elapsed time: 00:00:01
Finished recover at 03-NOV-25
```

## 37. Maintenant, Essayer d'ouvrir la base de données dans le mode open en Initialisant les fichiers de journal que constatez-vous?

```sh
RMAN> ALTER DATABASE OPEN RESETLOGS;
Statement processed
```

**Constat:** La base s'ouvre correctement. L'option `RESETLOGS` a recréé les fichiers de journalisation (Redo Logs) et synchronisé la base.

## 38. À partir la console SQLPLUS et en tant que SYS, afficher les groupes et leurs séquences et leurs statuts, que constatez-vous?

```sh
C:\Users\rabraghib> sqlplus / as sysdba
```

```sh
SQL> SELECT GROUP#, SEQUENCE#, STATUS from v$log;

    GROUP#  SEQUENCE# STATUS
---------- ---------- ----------------
         1          1 CURRENT
         2          0 UNUSED
         3          0 UNUSED
```

**Constat:** Les numéros de séquence (`SEQUENCE#`) ont été réinitialisés (repartis de 1 ou 0) suite à l'opération `RESETLOGS`. Une nouvelle incarnation de la base commence.
