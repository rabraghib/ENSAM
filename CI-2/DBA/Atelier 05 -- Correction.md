# Atelier 05 - Utilisateurs privilégiés

## 1. Se connectez en tant que SYS, par la suite, affichez la structure de la vue DBA_users

```sh
C:\Users\rabraghib> sqlplus / as sysdba
```

```sh
SQL> DESC DBA_USERS;
 Name                                      Null?    Type
 ----------------------------------------- -------- -----------------------------------------
 USERNAME                                  NOT NULL VARCHAR2(128)
 USER_ID                                   NOT NULL NUMBER
 PASSWORD                                           VARCHAR2(4000)
 ACCOUNT_STATUS                            NOT NULL VARCHAR2(32)
 LOCK_DATE                                          DATE
 EXPIRY_DATE                                        DATE
 DEFAULT_TABLESPACE                        NOT NULL VARCHAR2(30)
 TEMPORARY_TABLESPACE                      NOT NULL VARCHAR2(30)
 LOCAL_TEMP_TABLESPACE                              VARCHAR2(30)
 CREATED                                   NOT NULL DATE
 PROFILE                                   NOT NULL VARCHAR2(128)
 INITIAL_RSRC_CONSUMER_GROUP                        VARCHAR2(128)
 EXTERNAL_NAME                                      VARCHAR2(4000)
 PASSWORD_VERSIONS                                  VARCHAR2(17)
 EDITIONS_ENABLED                                   VARCHAR2(1)
 AUTHENTICATION_TYPE                                VARCHAR2(8)
 PROXY_ONLY_CONNECT                                 VARCHAR2(1)
 COMMON                                             VARCHAR2(3)
 LAST_LOGIN                                         TIMESTAMP(9) WITH TIME ZONE
 ORACLE_MAINTAINED                                  VARCHAR2(1)
 INHERITED                                          VARCHAR2(3)
 DEFAULT_COLLATION                                  VARCHAR2(100)
 IMPLICIT                                           VARCHAR2(3)
 ALL_SHARD                                          VARCHAR2(3)
 PASSWORD_CHANGE_DATE                               DATE
```

## 2. A partir la vue DBA_users, afficher les noms et les statuts des utilisateurs de votre base de données?

```sh
SQL> SELECT username, account_status FROM DBA_USERS;

USERNAME                            ACCOUNT_STATUS
----------------------------------- --------------------------------
SYS                                 OPEN
SYSTEM                              OPEN
XS$NULL                             EXPIRED & LOCKED
OJVMSYS                             LOCKED
LBACSYS                             LOCKED
OUTLN                               LOCKED
SYS$UMF                             LOCKED
DBSNMP                              LOCKED
APPQOSSYS                           LOCKED
DBSFWUSER                           LOCKED
GGSYS                               LOCKED
ANONYMOUS                           EXPIRED & LOCKED
CTXSYS                              EXPIRED & LOCKED
DVSYS                               LOCKED
DVF                                 LOCKED
GSMADMIN_INTERNAL                   LOCKED
MDSYS                               LOCKED
OLAPSYS                             LOCKED
XDB                                 LOCKED
WMSYS                               LOCKED
GSMCATUSER                          LOCKED
U4                                  OPEN
MDDATA                              LOCKED
SYSBACKUP                           LOCKED
REMOTE_SCHEDULER_AGENT              LOCKED
GSMUSER                             LOCKED
SYSRAC                              LOCKED
GSMROOTUSER                         LOCKED
SI_INFORMTN_SCHEMA                  LOCKED
U1                                  OPEN
AUDSYS                              LOCKED
DIP                                 LOCKED
ORDPLUGINS                          LOCKED
SYSKM                               LOCKED
ORDDATA                             LOCKED
ORACLE_OCM                          LOCKED
U2                                  OPEN
U3                                  LOCKED(TIMED)
SYSDG                               LOCKED
ORDSYS                              LOCKED

40 rows selected.
```

## 3. Créez les deux utilisateurs suivants:

```sh
SQL> CREATE USER rami IDENTIFIED BY ok QUOTA 5M ON users;

User created.
```

```sh
SQL> CREATE USER u5 IDENTIFIED BY ok QUOTA 10M ON users;

User created.
```

```sh
SQL> COLUMN USERNAME FORMAT A20
```

## 4. Affichez les informations de création de Rami, par exemple: USERNAME, CREATED, DEFAULT_TABLESPACE

```sh
SQL> SELECT username, account_status, CREATED, DEFAULT_TABLESPACE FROM dba_users WHERE username = 'RAMI'
  2  ;

USERNAME             ACCOUNT_STATUS                   CREATED   DEFAULT_TABLESPACE
-------------------- -------------------------------- --------- ------------------------------
RAMI                 OPEN                             19-OCT-25 USERS
```

## 5. Essayez à se connecter en tant que Rami, que constatez-vous?

```sh
SQL> CONNECT rami/ok;
ERROR:
ORA-01045: user RAMI lacks CREATE SESSION privilege; logon denied


Warning: You are no longer connected to ORACLE.
```

**Constat:** L'utilisateur a été créé mais ne possède pas le privilège système `CREATE SESSION` nécessaire pour se connecter à la base.

## 6. En tant que SYS, accordez les privilèges nécessaires pour la connexion de Rami.

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> GRANT CREATE SESSION TO RAMI;

Grant succeeded.
```

## 7. Essayez à se connecter en tant que Rami, que constatez-vous?

```sh
SQL> CONNECT rami/ok;
Connected.
```

**Constat:** La connexion réussit maintenant que le privilège `CREATE SESSION` a été accordé.

## 8. En tant que Rami, essayer de donner le privilège create sessoin à u5, que constatez-vous?

```sh
SQL> GRANT CREATE SESSION TO U5;
GRANT CREATE SESSION TO U5
*
ERROR at line 1:
ORA-01031: insufficient privileges
```

**Constat:** Rami possède le privilège pour lui-même, mais il n'a pas le droit de le transmettre à d'autres utilisateurs (option `WITH ADMIN OPTION` manquante).

## 9. En tant que SYS, réaccordez les privilèges create session à Rami avec l'option with admin option.

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> GRANT CREATE SESSION TO RAMI WITH ADMIN OPTION;

Grant succeeded.
```

## 10. En tant que Rami, essayer de donner le privilège create sessoin à u5, que constatez-vous?

```sh
SQL> CONNECT RAMI/ok;
Connected.
```

```sh
SQL> GRANT CREATE SESSION TO U5;

Grant succeeded.
```

**Constat:** L'opération réussit car Rami possède désormais le privilège avec l'option `WITH ADMIN OPTION`.

## 11. Essayez à se connecter en tant que u5, que constatez-vous?

```sh
SQL> CONNECT U5/ok;
Connected.
```

## 12. En tant que u5, changez le mot de passe à test? puis connectez-vous en tant que u5 avec le nouveau mot de passe? que constatez-vous?

```sh
SQL> ALTER USER U5 IDENTIFIED BY test;

User altered.
```

```sh
SQL> CONNECT U5/test;
Connected.
```

## 13. En tant que SYS, donnez à Rami le privilège create table pour la création des tables.

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> GRANT CREATE TABLE TO RAMI;

Grant succeeded.
```

## 14. On se connecte en tant que Rami pour la création de la table employe (code number(2))

```sh
SQL> CONNECT rami/ok;
Connected.
```

```sh
SQL> CREATE TABLE employe (code number(2));

Table created.
```

## 15. Insérez qlq lignes dans votre table EMPLOYE.

```sh
SQL> INSERT INTO employe VALUES (10);

1 row created.
```

```sh
SQL> INSERT INTO employe VALUES (20);

1 row created.
```

```sh
SQL> SELECT * FROM employe;

      CODE
----------
        10
        20
```

## 16. En tant que SYS, Sélectionnez la liste des privilèges accordés à RAMI en exécutant la requête ci-dessous et notez le résultat?

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> SELECT PRIVILEGE FROM dba_sys_privs WHERE GRANTEE='RAMI';

PRIVILEGE
----------------------------------------
CREATE TABLE
CREATE SESSION
```

## 17. Sélectionnez l'espace consommé par cette table avec la requête ci-dessous et notez le résultat?

```sh
SQL> CONNECT rami/ok;
Connected.
```

```sh
SQL> SELECT bytes FROM user_segments WHERE segment_name = 'EMPLOYE';

     BYTES
----------
     65536
```

## 18. Sélectionnez le nombre d'extent de la table employe avec la requête ci-dessous et notez le résultat?

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> SELECT segment_name, segment_type, extents FROM dba_segments WHERE segment_name = 'EMPLOYE';

SEGMENT_NAME                              SEGMENT_TYPE          EXTENTS
----------------------------------------- ------------------ ----------
EMPLOYE                                   TABLE                       1
```

## 19. Afficher la taille de tablespace users?

```sh
SQL> SELECT tablespace_name, bytes / 1024 / 1024 AS size_mb FROM dba_data_files WHERE tablespace_name = 'USERS';

TABLESPACE_NAME                   SIZE_MB
------------------------------ ----------
USERS                                   5
```

## 20. Afficher l'espace réservé alloué de tablespace user à rami.

```sh
SQL> SELECT username, tablespace_name, SUM(bytes) / 1024 / 1024 allocated_mb FROM dba_ts_quotas
  2  WHERE username = 'RAMI'
  3  GROUP BY username, tablespace_name;

USERNAME             TABLESPACE_NAME                ALLOCATED_MB
-------------------- ------------------------------ ------------
RAMI                 USERS                                 .0625
```

## 21. Déduire l'espace restant à rami après ses activités ci-dessus.

- **Quota total:** 5 Mo (défini à la création).
- **Espace utilisé:** 0.0625 Mo (vu à la question 20).
- **Espace restant:** `5 - 0.0625 = 4.9375 Mo`.

## 22. En tant que SYS, créez un autre utilisateur Siri avec le mot de passe test et les privilèges nécessaires de connexion?

```sh
SQL> SHOW USER;
USER is "SYS"
```

```sh
SQL> CREATE USER SIRI IDENTIFIED BY test;

User created.
```

```sh
SQL> GRANT CREATE SESSION TO SIRI;

Grant succeeded.
```

## 23. Se connectez en tant que Siri, essayez de consulter la table employe de Rami? que constatez-vous? et comment corrigez la situation?

```sh
SQL> CONNECT SIRI/test;
Connected.
```

```sh
SQL> SELECT * FROM employe;
SELECT * FROM employe
              *
ERROR at line 1:
ORA-00942: table or view does not exist
```

```sh
SQL> SELECT * FROM RAMI.employe;
SELECT * FROM RAMI.employe
                   *
ERROR at line 1:
ORA-00942: table or view does not exist
```

**Constat:** Siri ne peut pas voir la table `EMPLOYE`. Par défaut, les utilisateurs ne peuvent pas accéder aux objets des autres schémas sans autorisation explicite.

**Solution:** Le DBA (SYS) ou le propriétaire (RAMI) doit accorder le privilège `SELECT` sur l'objet spécifique à Siri.

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> GRANT SELECT ON RAMI.EMPLOYE TO SIRI;

Grant succeeded.
```

```sh
SQL> CONNECT SIRI/test;
Connected.
```

```sh
SQL> SELECT * FROM RAMI.employe;

      CODE
----------
        10
        20
```

## 24. En tant que sys, supprimez l'utilisateur Rami et vérifiez le résultat?

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> DROP USER RAMI CASCADE;

User dropped.
```

**Vérification:** L'utilisateur RAMI est supprimé. L'option `CASCADE` a également supprimé tous les objets lui appartenant (la table `EMPLOYE`).
