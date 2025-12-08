# Atelier 03 - Datafile

## 1. Se connectez en tant que sys, par la suite créer un fichier spool tpDataFile.txt

```sh
C:\Users\rabraghib> sqlplus / as sysdba
```

```sh
SQL> spool tpDataFile.txt
```

## 2. Afficher les structures des vues système dba_tablespaces et V$tablespace

```sh
SQL> DESC dba_tablespaces;
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 TABLESPACE_NAME                           NOT NULL VARCHAR2(30)
 BLOCK_SIZE                                NOT NULL NUMBER
 INITIAL_EXTENT                                     NUMBER
 NEXT_EXTENT                                        NUMBER
 MIN_EXTENTS                               NOT NULL NUMBER
 MAX_EXTENTS                                        NUMBER
 MAX_SIZE                                           NUMBER
 PCT_INCREASE                                       NUMBER
 MIN_EXTLEN                                         NUMBER
 STATUS                                             VARCHAR2(9)
 CONTENTS                                           VARCHAR2(21)
 LOGGING                                            VARCHAR2(9)
 FORCE_LOGGING                                      VARCHAR2(3)
 EXTENT_MANAGEMENT                                  VARCHAR2(10)
 ALLOCATION_TYPE                                    VARCHAR2(9)
 PLUGGED_IN                                         VARCHAR2(3)
 SEGMENT_SPACE_MANAGEMENT                           VARCHAR2(6)
 DEF_TAB_COMPRESSION                                VARCHAR2(8)
 RETENTION                                          VARCHAR2(11)
 BIGFILE                                            VARCHAR2(3)
 PREDICATE_EVALUATION                               VARCHAR2(7)
 ENCRYPTED                                          VARCHAR2(3)
 COMPRESS_FOR                                       VARCHAR2(30)
 DEF_INMEMORY                                       VARCHAR2(8)
 DEF_INMEMORY_PRIORITY                              VARCHAR2(8)
 DEF_INMEMORY_DISTRIBUTE                            VARCHAR2(15)
 DEF_INMEMORY_COMPRESSION                           VARCHAR2(17)
 DEF_INMEMORY_DUPLICATE                             VARCHAR2(13)
 SHARED                                             VARCHAR2(13)
 DEF_INDEX_COMPRESSION                              VARCHAR2(8)
 INDEX_COMPRESS_FOR                                 VARCHAR2(13)
 DEF_CELLMEMORY                                     VARCHAR2(14)
 DEF_INMEMORY_SERVICE                               VARCHAR2(12)
 DEF_INMEMORY_SERVICE_NAME                          VARCHAR2(1000)
 LOST_WRITE_PROTECT                                 VARCHAR2(7)
 CHUNK_TABLESPACE                                   VARCHAR2(1)
```

```sh
SQL> DESC V$tablespace
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 TS#                                                NUMBER
 NAME                                               VARCHAR2(30)
 INCLUDED_IN_DATABASE_BACKUP                        VARCHAR2(3)
 BIGFILE                                            VARCHAR2(3)
 FLASHBACK_ON                                       VARCHAR2(3)
 ENCRYPT_IN_BACKUP                                  VARCHAR2(3)
 CON_ID                                             NUMBER
```

## 3. A partir de la vue dba_tablespaces, Affichez le nom, l'état et le type des tablespaces de votre base de données?

```sh
SQL> SELECT tablespace_name, status, contents FROM DBA_TABLESPACES;

TABLESPACE_NAME                STATUS    CONTENTS
------------------------------ --------- ---------------------
SYSTEM                         ONLINE    PERMANENT
SYSAUX                         ONLINE    PERMANENT
UNDOTBS1                       ONLINE    UNDO
TEMP                           ONLINE    TEMPORARY
USERS                          ONLINE    PERMANENT
```

## 4. Créer un répertoire oradata dans la partition C:\ ou D:\

```sh
C:\Users\rabraghib> mkdir D:/GitHub/Study/S7/DBA/log
```

## 5. Créez des tablespaces permanents avec les paramètres ci-dessous et vérifiez le résultat?

```sh
SQL> CREATE TABLESPACE S1 DATAFILE 'D:\GitHub\Study\S7\DBA\log\f1.dbf' SIZE 50M;

Tablespace created.
```

```sh
SQL> CREATE TABLESPACE S2 DATAFILE 'D:\GitHub\Study\S7\DBA\log\f2.dbf' SIZE 10M;

Tablespace created.
```

```sh
SQL> CREATE TABLESPACE S3 DATAFILE 'D:\GitHub\Study\S7\DBA\log\f3.dbf' SIZE 10M;

Tablespace created.
```

```sh
SQL> SELECT tablespace_name, status, contents FROM DBA_TABLESPACES;

TABLESPACE_NAME                STATUS    CONTENTS
------------------------------ --------- ---------------------
SYSTEM                         ONLINE    PERMANENT
SYSAUX                         ONLINE    PERMANENT
UNDOTBS1                       ONLINE    UNDO
TEMP                           ONLINE    TEMPORARY
USERS                          ONLINE    PERMANENT
S1                             ONLINE    PERMANENT
S2                             ONLINE    PERMANENT
S3                             ONLINE    PERMANENT

8 rows selected.
```

## 6. Afficher la structure de la vues système dba_data_files.

```sh
SQL> DESC dba_data_files;
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 FILE_NAME                                          VARCHAR2(513)
 FILE_ID                                            NUMBER
 TABLESPACE_NAME                                    VARCHAR2(30)
 BYTES                                              NUMBER
 BLOCKS                                             NUMBER
 STATUS                                             VARCHAR2(9)
 RELATIVE_FNO                                       NUMBER
 AUTOEXTENSIBLE                                     VARCHAR2(3)
 MAXBYTES                                           NUMBER
 MAXBLOCKS                                          NUMBER
 INCREMENT_BY                                       NUMBER
 USER_BYTES                                         NUMBER
 USER_BLOCKS                                        NUMBER
 ONLINE_STATUS                                      VARCHAR2(7)
 LOST_WRITE_PROTECT                                 VARCHAR2(7)
```

## 7. A partir de la vue dba_data_files, Affichez les tablespaces et les fichiers associés?

```sh
SQL> SELECT FILE_NAME, TABLESPACE_NAME FROM DBA_DATA_FILES;

FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME
------------------------------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NG5WCKMQ_.DBF
SYSTEM

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NG5WDBS3_.DBF
SYSAUX

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NG5WDSXO_.DBF
UNDOTBS1


FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME
------------------------------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NG5WDV1H_.DBF
USERS

D:\GITHUB\STUDY\S7\DBA\LOG\F1.DBF
S1

D:\GITHUB\STUDY\S7\DBA\LOG\F2.DBF
S2


FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME
------------------------------
D:\GITHUB\STUDY\S7\DBA\LOG\F3.DBF
S3


7 rows selected.
```

## 8. Mettez le tablespace S3 en lecture seule et vérifiez le résultat?

```sh
SQL> ALTER TABLESPACE S3 READ ONLY;

Tablespace altered.
```

```sh
SQL> SELECT TABLESPACE_NAME, STATUS FROM DBA_TABLESPACES;

TABLESPACE_NAME                STATUS
------------------------------ ---------
SYSTEM                         ONLINE
SYSAUX                         ONLINE
UNDOTBS1                       ONLINE
TEMP                           ONLINE
USERS                          ONLINE
S1                             ONLINE
S2                             ONLINE
S3                             READ ONLY

8 rows selected.
```

## 9. Augmentez la taille de fichier associé au tablespace S2 par 5m d’espace supplémentaire et vérifiez le résultat?

```sh
SQL> ALTER DATABASE DATAFILE 'D:\GitHub\Study\S7\DBA\log\f2.dbf' RESIZE 15M;

Database altered.
```

```sh
SQL> SELECT FILE_NAME, BYTES/1024/1024 AS SIZE_MB FROM DBA_DATA_FILES;

FILE_NAME
--------------------------------------------------------------------------------
   SIZE_MB
----------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NG5WCKMQ_.DBF
       890

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NG5WDBS3_.DBF
       480

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NG5WDSXO_.DBF
        65


FILE_NAME
--------------------------------------------------------------------------------
   SIZE_MB
----------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NG5WDV1H_.DBF
         5

D:\GITHUB\STUDY\S7\DBA\LOG\F1.DBF
        50

D:\GITHUB\STUDY\S7\DBA\LOG\F2.DBF
        15


FILE_NAME
--------------------------------------------------------------------------------
   SIZE_MB
----------
D:\GITHUB\STUDY\S7\DBA\LOG\F3.DBF
        10


7 rows selected.
```

## 10.Ajoutez un fichier supplémentaire f4.dbf de 15m au tablespace S2, puis vérifiez le résultat?

```sh
SQL> ALTER TABLESPACE S2 ADD DATAFILE 'D:\GitHub\Study\S7\DBA\log\f4.dbf' SIZE 15M;

Tablespace altered.
```

```sh
SQL> SELECT FILE_NAME, TABLESPACE_NAME, BYTES/1024/1024 AS SIZE_MB FROM DBA_DATA_FILES;

FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME                   SIZE_MB
------------------------------ ----------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NG5WCKMQ_.DBF
SYSTEM                                890

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NG5WDBS3_.DBF
SYSAUX                                480

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NG5WDSXO_.DBF
UNDOTBS1                               65


FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME                   SIZE_MB
------------------------------ ----------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NG5WDV1H_.DBF
USERS                                   5

D:\GITHUB\STUDY\S7\DBA\LOG\F1.DBF
S1                                     50

D:\GITHUB\STUDY\S7\DBA\LOG\F2.DBF
S2                                     15


FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME                   SIZE_MB
------------------------------ ----------
D:\GITHUB\STUDY\S7\DBA\LOG\F4.DBF
S2                                     15

D:\GITHUB\STUDY\S7\DBA\LOG\F3.DBF
S3                                     10


8 rows selected.
```

## 11.Essayez de créer une table formation (titre varchar2(20)) dans le tablespace S3? que se passe-t-il? quoi faire pour exécuter correctement cette requête? proposer une solution pour la création de la table formation dans le tablespace S3.

```sh
SQL> CREATE TABLE formation (titre VARCHAR2(20)) TABLESPACE S3;
CREATE TABLE formation (titre VARCHAR2(20)) TABLESPACE S3
*
ERROR at line 1:
ORA-01647: tablespace 'S3' is read-only, cannot allocate space in it
```

**Explication:** L'erreur `ORA-01647` survient car le tablespace `S3` est en mode **READ ONLY**. Aucune écriture (création de table) n'est autorisée.

```sh
SQL> ALTER TABLESPACE S3 READ WRITE;

Tablespace altered.
```

```sh
SQL> CREATE TABLE formation (titre VARCHAR2(20)) TABLESPACE S3;

Table created.
```

## 12.Insérez les deux lignes suivantes (php, html) dans la table formation?

```sh
SQL> INSERT INTO formation VALUES ('php');

1 row created.
```

```sh
SQL> INSERT INTO formation VALUES ('html');

1 row created.
```

## 13.Mettez le tablespace S3 hors ligne? puis essayez d’afficher le contenu de la table formation? que se passe-t-il? quoi faire pour exécuter correctement cette requête?

```sh
SQL> ALTER TABLESPACE S3 OFFLINE;

Tablespace altered.
```

```sh
SQL> SELECT * FROM formation;
SELECT * FROM formation
              *
ERROR at line 1:
ORA-00376: file 15 cannot be read at this time
ORA-01110: data file 15: 'D:\GITHUB\STUDY\S7\DBA\LOG\F3.DBF'
```

**Explication:** Les fichiers de données sont inaccessibles lorsque le tablespace est **OFFLINE**.

**Solution:** Il faut remettre le tablespace en ligne pour lire les données.

```sh
SQL> ALTER TABLESPACE S3 ONLINE;
SQL> SELECT * FROM formation;
```

## 14.Supprimerez uniquement le tablespace S1 et garder le fichier associé, puis vérifiez-le résultat?

```sh
SQL> DROP TABLESPACE S1;

Tablespace dropped.
```

```sh
SQL> SELECT FILE_NAME, TABLESPACE_NAME FROM DBA_DATA_FILES;

FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME
------------------------------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NG5WCKMQ_.DBF
SYSTEM

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NG5WDBS3_.DBF
SYSAUX

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NG5WDSXO_.DBF
UNDOTBS1


FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME
------------------------------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NG5WDV1H_.DBF
USERS

D:\GITHUB\STUDY\S7\DBA\LOG\F2.DBF
S2

D:\GITHUB\STUDY\S7\DBA\LOG\F4.DBF
S2


FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME
------------------------------
D:\GITHUB\STUDY\S7\DBA\LOG\F3.DBF
S3


7 rows selected.
```

## 15.Supprimerez le tablespace S2 et le fichier associé, puis vérifiez-le résultat?

```sh
SQL> DROP TABLESPACE S2 INCLUDING CONTENTS AND DATAFILES;

Tablespace dropped.
```

```sh
SQL> SELECT TABLESPACE_NAME, STATUS FROM DBA_TABLESPACES;

TABLESPACE_NAME                STATUS
------------------------------ ---------
SYSTEM                         ONLINE
SYSAUX                         ONLINE
UNDOTBS1                       ONLINE
TEMP                           ONLINE
USERS                          ONLINE
S3                             OFFLINE

6 rows selected.
```

```sh
SQL> SELECT FILE_NAME, TABLESPACE_NAME FROM DBA_DATA_FILES;

FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME
------------------------------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NG5WCKMQ_.DBF
SYSTEM

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NG5WDBS3_.DBF
SYSAUX

C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NG5WDSXO_.DBF
UNDOTBS1


FILE_NAME
--------------------------------------------------------------------------------
TABLESPACE_NAME
------------------------------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NG5WDV1H_.DBF
USERS

D:\GITHUB\STUDY\S7\DBA\LOG\F3.DBF
S3
```

```sh
SQL> SELECT file_name FROM dba_data_files;

FILE_NAME
--------------------------------------------------------------------------------
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSTEM_NG5WCKMQ_.DBF
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_SYSAUX_NG5WDBS3_.DBF
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_UNDOTBS1_NG5WDSXO_.DBF
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\DATAFILE\O1_MF_USERS_NG5WDV1H_.DBF
D:\GITHUB\STUDY\S7\DBA\LOG\F3.DBF
```

```sh
SQL> spool off
```

## 16.Créer un répertoire Data2 à coté de répertoire Data.

```sh
C:\Users\rabraghib> mkdir D:/GitHub/Study/S7/DBA/Data2
```

## 17.Proposez les étapes à suivre pour déplacer le fichier de données associé au tablespace S3 dans le répertoire Data2, testez l’impact de votre proposition sur le contenu de la table formation, Que contactez-vous?

**1. Mettre le tablespace hors ligne:**

```sh
SQL> ALTER TABLESPACE S3 OFFLINE;
```

**2. Déplacer le fichier physiquement (Commande OS):**

```sh
C:\Users\rabraghib> mv D:/GitHub/Study/S7/DBA/log/f3.dbf D:/GitHub/Study/S7/DBA/Data2/f3.dbf
```

**3. Renommer le fichier au niveau de la base de données:**

```sh
SQL> ALTER TABLESPACE S3 RENAME DATAFILE 'D:\GitHub\Study\S7\DBA\log\f3.dbf' TO 'D:\GitHub\Study\S7\DBA\Data2\f3.dbf';
```

**4. Remettre le tablespace en ligne:**

```sh
SQL> ALTER TABLESPACE S3 ONLINE;
```

**5. Vérification (Impact):**

```sh
SQL> SELECT * FROM formation;
```

**Constat:** Les données sont toujours accessibles et intactes (`php`, `html`).
Le déplacement physique n'affecte pas le contenu logique une fois le lien rétabli.
