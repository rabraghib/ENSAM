# Atelier 01 - Gestion d’instance

## 1. Affichez le service de l'instance de votre base de données, et notez son nom.

Exécuter `services.msc` dans Windows.

**Nom du service:** OracleServiceDBA ('dba' est le nom d'instance).

## 2. Assurer que le service de votre instance est démarré.

Vérifier dans la console des services que le statut est "En cours d'exécution".

Sinon, clic droit > Démarrer.

## 3. Lancez la console SQLPLUS en tant qu'administrateur, et se connecter en tant que sys.

```sh
C:\Users\rabraghib> sqlplus / as sysdba
```

## 4. Afficher le login de l'utilisateur connecté.

```sh
SQL> show user;
```

## 5. Créez un fichier de spool nommé tp4.txt avec la commande appropriée.

```sh
SQL> spool c:\tp4.txt
```

## 6. Afficher la structure de vue système V$instance.

```sh
SQL> desc v$instance
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 INSTANCE_NUMBER                                    NUMBER
 INSTANCE_NAME                                      VARCHAR2(16)
 HOST_NAME                                          VARCHAR2(64)
 VERSION                                            VARCHAR2(17)
 VERSION_LEGACY                                     VARCHAR2(17)
 VERSION_FULL                                       VARCHAR2(17)
 STARTUP_TIME                                       DATE
 STATUS                                             VARCHAR2(12)
 PARALLEL                                           VARCHAR2(3)
 THREAD#                                            NUMBER
 ARCHIVER                                           VARCHAR2(7)
 LOG_SWITCH_WAIT                                    VARCHAR2(15)
 LOGINS                                             VARCHAR2(10)
 SHUTDOWN_PENDING                                   VARCHAR2(3)
 DATABASE_STATUS                                    VARCHAR2(17)
 INSTANCE_ROLE                                      VARCHAR2(18)
 ACTIVE_STATE                                       VARCHAR2(9)
 BLOCKED                                            VARCHAR2(3)
 CON_ID                                             NUMBER
 INSTANCE_MODE                                      VARCHAR2(11)
 EDITION                                            VARCHAR2(7)
 FAMILY                                             VARCHAR2(80)
 DATABASE_TYPE                                      VARCHAR2(15)
```

## 7. Affichez les informations de l'instance à partir la vue système V$instance, et interprétez le résultat.

```sh
SQL> SELECT instance_name, status, database_status, edition FROM v$instance;

INSTANCE_NAME    STATUS       DATABASE_STATUS   EDITION
---------------- ------------ ----------------- -------
dba              OPEN         ACTIVE            EE
```

## 8. Afficher la structure de vue système V$database.

```sh
SQL> desc v$database;
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 DBID                                               NUMBER
 NAME                                               VARCHAR2(9)
 CREATED                                            DATE
 RESETLOGS_CHANGE#                                  NUMBER
 RESETLOGS_TIME                                     DATE
 PRIOR_RESETLOGS_CHANGE#                            NUMBER
 PRIOR_RESETLOGS_TIME                               DATE
 LOG_MODE                                           VARCHAR2(12)
 CHECKPOINT_CHANGE#                                 NUMBER
 ARCHIVE_CHANGE#                                    NUMBER
 CONTROLFILE_TYPE                                   VARCHAR2(7)
 CONTROLFILE_CREATED                                DATE
 CONTROLFILE_SEQUENCE#                              NUMBER
 CONTROLFILE_CHANGE#                                NUMBER
 CONTROLFILE_TIME                                   DATE
 OPEN_RESETLOGS                                     VARCHAR2(11)
 VERSION_TIME                                       DATE
 OPEN_MODE                                          VARCHAR2(20)
 PROTECTION_MODE                                    VARCHAR2(20)
 PROTECTION_LEVEL                                   VARCHAR2(20)
 REMOTE_ARCHIVE                                     VARCHAR2(8)
 ACTIVATION#                                        NUMBER
 SWITCHOVER#                                        NUMBER
 DATABASE_ROLE                                      VARCHAR2(16)
 ARCHIVELOG_CHANGE#                                 NUMBER
 ARCHIVELOG_COMPRESSION                             VARCHAR2(8)
 SWITCHOVER_STATUS                                  VARCHAR2(20)
 DATAGUARD_BROKER                                   VARCHAR2(8)
 GUARD_STATUS                                       VARCHAR2(7)
 SUPPLEMENTAL_LOG_DATA_MIN                          VARCHAR2(8)
 SUPPLEMENTAL_LOG_DATA_PK                           VARCHAR2(3)
 SUPPLEMENTAL_LOG_DATA_UI                           VARCHAR2(3)
 FORCE_LOGGING                                      VARCHAR2(39)
 PLATFORM_ID                                        NUMBER
 PLATFORM_NAME                                      VARCHAR2(101)
 RECOVERY_TARGET_INCARNATION#                       NUMBER
 LAST_OPEN_INCARNATION#                             NUMBER
 CURRENT_SCN                                        NUMBER
 FLASHBACK_ON                                       VARCHAR2(18)
 SUPPLEMENTAL_LOG_DATA_FK                           VARCHAR2(3)
 SUPPLEMENTAL_LOG_DATA_ALL                          VARCHAR2(3)
 DB_UNIQUE_NAME                                     VARCHAR2(30)
 STANDBY_BECAME_PRIMARY_SCN                         NUMBER
 FS_FAILOVER_MODE                                   VARCHAR2(19)
 FS_FAILOVER_STATUS                                 VARCHAR2(22)
 FS_FAILOVER_CURRENT_TARGET                         VARCHAR2(30)
 FS_FAILOVER_THRESHOLD                              NUMBER
 FS_FAILOVER_OBSERVER_PRESENT                       VARCHAR2(7)
 FS_FAILOVER_OBSERVER_HOST                          VARCHAR2(512)
 CONTROLFILE_CONVERTED                              VARCHAR2(3)
 PRIMARY_DB_UNIQUE_NAME                             VARCHAR2(30)
 SUPPLEMENTAL_LOG_DATA_PL                           VARCHAR2(3)
 MIN_REQUIRED_CAPTURE_CHANGE#                       NUMBER
 CDB                                                VARCHAR2(3)
 CON_ID                                             NUMBER
 PENDING_ROLE_CHANGE_TASKS                          VARCHAR2(512)
 CON_DBID                                           NUMBER
 FORCE_FULL_DB_CACHING                              VARCHAR2(3)
 SUPPLEMENTAL_LOG_DATA_SR                           VARCHAR2(3)
```

## 9. Affichez les informations de la base de données à partir la vue système V$database, et interprétez le résultat.

```sh
SQL> SELECT name, CDB, open_mode from v$database;

NAME      CDB OPEN_MODE
--------- --- --------------------
DBA       YES READ WRITE
```

## 10. A partir la console SQLPLUS et en tant que SYS, arrêtez la base de données dans le mode immediate ? et notez les étapes d'arrêts de la base de données.

```sh
SQL> shutdown immediate;
Database closed.
Database dismounted.
ORACLE instance shut down.
```

**Étapes d'arrêt:**

1.  **Database closed:** Fermeture des fichiers de données et redo logs.
2.  **Database dismounted:** Dissociation de la base de l'instance (fermeture fichier de contrôle).
3.  **Instance shut down:** Libération de la SGA et arrêt des processus d'arrière-plan.

## 11. Maintenant, démarrez l'instance dans le mode nomount, et notez la taille allouée à votre instance.

```sh
SQL> startup nomount;
ORACLE instance started.

Total System Global Area 8959033256 bytes
Fixed Size                 12816296 bytes
Variable Size            1543503872 bytes
Database Buffers         7381975040 bytes
Redo Buffers               20738048 bytes
```

**Taille allouée (Total SGA):** 8959033256 bytes (environ 8.34 Go).

## 12. Tapez la requête ci-dessous (concernant l'instance)? Notez votre observation.

```sh
SQL> SELECT instance_name, startup_time, status from v$instance;

INSTANCE_NAME    STARTUP_T STATUS
---------------- --------- ------------
dba              06-OCT-25 STARTED
```

**Observation:** L'état est **STARTED**.

L'instance est démarrée (mémoire allouée + processus lancés), mais la base de données n'est pas encore montée (fichiers de contrôle non lus).

## 13. Basculez la base de données dans le mode mount puis dans le mode open? vérifiez le statut de chaque état avec la requête ci-dessus? Notez votre observation.

```sh
SQL>  alter database mount;

Database altered.
```

```sh
SQL> SELECT instance_name, startup_time, status from v$instance;

INSTANCE_NAME    STARTUP_T STATUS
---------------- --------- ------------
dba              06-OCT-25 MOUNTED
```

```sh
SQL>  alter database open;

Database altered.
```

**Observation:**

- **MOUNTED:** Le fichier de contrôle est ouvert/lu. L'instance connaît la structure de la base.
- **OPEN:** Les fichiers de données sont ouverts. La base est active et accessible en lecture/écriture (`READ WRITE`).

## 14. Tapez les deux commandes suivantes (concernant la SGA) et comparez les résultats.

```sh
SQL>  select * from v$sga;

NAME                      VALUE     CON_ID
-------------------- ---------- ----------
Fixed Size             12816296          0
Variable Size        1543503872          0
Database Buffers     7381975040          0
Redo Buffers           20738048          0
```

```sh
SQL> show sga;

Total System Global Area 8959033256 bytes
Fixed Size                 12816296 bytes
Variable Size            1543503872 bytes
Database Buffers         7381975040 bytes
Redo Buffers               20738048 bytes
```

## 15. Afficher la structure de vue système v$process.

```sh
SQL>  desc v$process;
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 ADDR                                               RAW(8)
 PID                                                NUMBER
 SOSID                                              VARCHAR2(24)
 SPID                                               VARCHAR2(24)
 STID                                               VARCHAR2(24)
 EXECUTION_TYPE                                     VARCHAR2(20)
 PNAME                                              VARCHAR2(5)
 USERNAME                                           VARCHAR2(15)
 SERIAL#                                            NUMBER
 TERMINAL                                           VARCHAR2(16)
 PROGRAM                                            VARCHAR2(64)
 TRACEID                                            VARCHAR2(255)
 TRACEFILE                                          VARCHAR2(513)
 BACKGROUND                                         VARCHAR2(1)
 LATCHWAIT                                          VARCHAR2(16)
 LATCHSPIN                                          VARCHAR2(16)
 PGA_USED_MEM                                       NUMBER
 PGA_ALLOC_MEM                                      NUMBER
 PGA_FREEABLE_MEM                                   NUMBER
 PGA_MAX_MEM                                        NUMBER
 NUMA_DEFAULT                                       NUMBER
 NUMA_CURR                                          NUMBER
 CPU_USED                                           NUMBER
 CON_ID                                             NUMBER
```

## 16. Affichez les informations de l'instance à partir la vue système V instance (utilisateurs et mémoire PGA).

```sh
SQL> select pname, username, PGA_USED_MEM from v$process;

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
                                 0
PMON  OracleServiceDB      2072658
CLMN  OracleServiceDB      2072658
PSP0  OracleServiceDB      2052850
VKTM  OracleServiceDB      2049170
GEN0  OracleServiceDB      2087922
MMAN  OracleServiceDB      2052850
VKRM  OracleServiceDB      2052946
GEN1  OracleServiceDB      2053842
DIAG  OracleServiceDB      2049082
DBRM  OracleServiceDB      3736834

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
SVCB  OracleServiceDB      2163546
PMAN  OracleServiceDB      2055482
DIA0  OracleServiceDB     10687594
DBW0  OracleServiceDB      8348418
DBW1  OracleServiceDB      8348122
LGWR  OracleServiceDB      2236458
CKPT  OracleServiceDB      2095250
LG00  OracleServiceDB      1916282
SMON  OracleServiceDB      2165522
LG01  OracleServiceDB      1916282
SMCO  OracleServiceDB      2052946

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
RECO  OracleServiceDB      2611346
W000  OracleServiceDB      1919754
LREG  OracleServiceDB      3351842
W001  OracleServiceDB      1919754
PXMN  OracleServiceDB      2052850
      OracleServiceDB      6974810
MMON  OracleServiceDB      6804594
MMNL  OracleServiceDB      2070994
D000  OracleServiceDB      2270714
S000  OracleServiceDB      1570850
TMON  OracleServiceDB      2052850

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
M000  OracleServiceDB      3038170
TT00  OracleServiceDB     19171186
TT01  OracleServiceDB      1915978
TT02  OracleServiceDB      1915978
AQPC  OracleServiceDB      2054922
W002  OracleServiceDB      1915978
P000  OracleServiceDB      1558010
P001  OracleServiceDB      1558010
P002  OracleServiceDB      1558010
P003  OracleServiceDB      1558010
P004  OracleServiceDB      1558010

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
P005  OracleServiceDB      1558010
P006  OracleServiceDB      1558010
P007  OracleServiceDB      1558010
P008  OracleServiceDB      1558010
P009  OracleServiceDB      1558010
P00A  OracleServiceDB      1558010
P00B  OracleServiceDB      1558010
P00C  OracleServiceDB      1558010
P00D  OracleServiceDB      1558010
P00E  OracleServiceDB      1558010
P00F  OracleServiceDB      1558010

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
P00G  OracleServiceDB      1558010
P00H  OracleServiceDB      1558010
P00I  OracleServiceDB      1558010
P00J  OracleServiceDB      1558010
P00K  OracleServiceDB      1558010
P00L  OracleServiceDB      1558010
P00M  OracleServiceDB      1558010
P00N  OracleServiceDB      1558010
P00O  OracleServiceDB      1558010
P00P  OracleServiceDB      1558010
P00Q  OracleServiceDB      1558010

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
P00R  OracleServiceDB      1558010
P00S  OracleServiceDB      1558010
P00T  OracleServiceDB      1558010
CJQ0  OracleServiceDB      3340778
P00U  OracleServiceDB      1558010
P00V  OracleServiceDB      1558010
W003  OracleServiceDB      1915978
J000  OracleServiceDB      2090170
W004  OracleServiceDB      1982370
M001  OracleServiceDB      2842074
M002  OracleServiceDB      2528722

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
M003  OracleServiceDB      2050266
QM02  OracleServiceDB      1921730
M004  OracleServiceDB      1916138
J001  OracleServiceDB      1915978
Q002  OracleServiceDB      3247058
Q003  OracleServiceDB      2121922

83 rows selected.
```

## 17. Fermer votre fichier spool avec la commande appropriée.

```sh
SQL> spool off
```

## 18. Afficher le fichier Tp4.txt, que constatez-vous?

**Constat:** Le fichier `tp4.txt` contient l'historique séquentiel exact de toutes les commandes SQL saisies et de leurs résultats d'exécution (logs) entre l'activation du spool et sa fermeture.

Fichier complet Tp4.txt:

```sh
SQL> desc v$instance
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 INSTANCE_NUMBER                                    NUMBER
 INSTANCE_NAME                                      VARCHAR2(16)
 HOST_NAME                                          VARCHAR2(64)
 VERSION                                            VARCHAR2(17)
 VERSION_LEGACY                                     VARCHAR2(17)
 VERSION_FULL                                       VARCHAR2(17)
 STARTUP_TIME                                       DATE
 STATUS                                             VARCHAR2(12)
 PARALLEL                                           VARCHAR2(3)
 THREAD#                                            NUMBER
 ARCHIVER                                           VARCHAR2(7)
 LOG_SWITCH_WAIT                                    VARCHAR2(15)
 LOGINS                                             VARCHAR2(10)
 SHUTDOWN_PENDING                                   VARCHAR2(3)
 DATABASE_STATUS                                    VARCHAR2(17)
 INSTANCE_ROLE                                      VARCHAR2(18)
 ACTIVE_STATE                                       VARCHAR2(9)
 BLOCKED                                            VARCHAR2(3)
 CON_ID                                             NUMBER
 INSTANCE_MODE                                      VARCHAR2(11)
 EDITION                                            VARCHAR2(7)
 FAMILY                                             VARCHAR2(80)
 DATABASE_TYPE                                      VARCHAR2(15)

SQL> SELECT instance_name, status, database_status, edition FROM v$instance;

INSTANCE_NAME    STATUS       DATABASE_STATUS   EDITION
---------------- ------------ ----------------- -------
dba              OPEN         ACTIVE            EE

SQL> desc v$database;
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 DBID                                               NUMBER
 NAME                                               VARCHAR2(9)
 CREATED                                            DATE
 RESETLOGS_CHANGE#                                  NUMBER
 RESETLOGS_TIME                                     DATE
 PRIOR_RESETLOGS_CHANGE#                            NUMBER
 PRIOR_RESETLOGS_TIME                               DATE
 LOG_MODE                                           VARCHAR2(12)
 CHECKPOINT_CHANGE#                                 NUMBER
 ARCHIVE_CHANGE#                                    NUMBER
 CONTROLFILE_TYPE                                   VARCHAR2(7)
 CONTROLFILE_CREATED                                DATE
 CONTROLFILE_SEQUENCE#                              NUMBER
 CONTROLFILE_CHANGE#                                NUMBER
 CONTROLFILE_TIME                                   DATE
 OPEN_RESETLOGS                                     VARCHAR2(11)
 VERSION_TIME                                       DATE
 OPEN_MODE                                          VARCHAR2(20)
 PROTECTION_MODE                                    VARCHAR2(20)
 PROTECTION_LEVEL                                   VARCHAR2(20)
 REMOTE_ARCHIVE                                     VARCHAR2(8)
 ACTIVATION#                                        NUMBER
 SWITCHOVER#                                        NUMBER
 DATABASE_ROLE                                      VARCHAR2(16)
 ARCHIVELOG_CHANGE#                                 NUMBER
 ARCHIVELOG_COMPRESSION                             VARCHAR2(8)
 SWITCHOVER_STATUS                                  VARCHAR2(20)
 DATAGUARD_BROKER                                   VARCHAR2(8)
 GUARD_STATUS                                       VARCHAR2(7)
 SUPPLEMENTAL_LOG_DATA_MIN                          VARCHAR2(8)
 SUPPLEMENTAL_LOG_DATA_PK                           VARCHAR2(3)
 SUPPLEMENTAL_LOG_DATA_UI                           VARCHAR2(3)
 FORCE_LOGGING                                      VARCHAR2(39)
 PLATFORM_ID                                        NUMBER
 PLATFORM_NAME                                      VARCHAR2(101)
 RECOVERY_TARGET_INCARNATION#                       NUMBER
 LAST_OPEN_INCARNATION#                             NUMBER
 CURRENT_SCN                                        NUMBER
 FLASHBACK_ON                                       VARCHAR2(18)
 SUPPLEMENTAL_LOG_DATA_FK                           VARCHAR2(3)
 SUPPLEMENTAL_LOG_DATA_ALL                          VARCHAR2(3)
 DB_UNIQUE_NAME                                     VARCHAR2(30)
 STANDBY_BECAME_PRIMARY_SCN                         NUMBER
 FS_FAILOVER_MODE                                   VARCHAR2(19)
 FS_FAILOVER_STATUS                                 VARCHAR2(22)
 FS_FAILOVER_CURRENT_TARGET                         VARCHAR2(30)
 FS_FAILOVER_THRESHOLD                              NUMBER
 FS_FAILOVER_OBSERVER_PRESENT                       VARCHAR2(7)
 FS_FAILOVER_OBSERVER_HOST                          VARCHAR2(512)
 CONTROLFILE_CONVERTED                              VARCHAR2(3)
 PRIMARY_DB_UNIQUE_NAME                             VARCHAR2(30)
 SUPPLEMENTAL_LOG_DATA_PL                           VARCHAR2(3)
 MIN_REQUIRED_CAPTURE_CHANGE#                       NUMBER
 CDB                                                VARCHAR2(3)
 CON_ID                                             NUMBER
 PENDING_ROLE_CHANGE_TASKS                          VARCHAR2(512)
 CON_DBID                                           NUMBER
 FORCE_FULL_DB_CACHING                              VARCHAR2(3)
 SUPPLEMENTAL_LOG_DATA_SR                           VARCHAR2(3)

SQL> SELECT name, CDB, open_mode from v$database;

NAME      CDB OPEN_MODE
--------- --- --------------------
DBA       YES READ WRITE

SQL> shutdown immediate;
Database closed.
Database dismounted.
ORACLE instance shut down.
SQL> startup nomount;
ORACLE instance started.

Total System Global Area 8959033256 bytes
Fixed Size                 12816296 bytes
Variable Size            1543503872 bytes
Database Buffers         7381975040 bytes
Redo Buffers               20738048 bytes
SQL> SELECT instance_name, startup_time, status from v$instance;

INSTANCE_NAME    STARTUP_T STATUS
---------------- --------- ------------
dba              06-OCT-25 STARTED

SQL>  alter database mount;

Database altered.

SQL> SELECT instance_name, startup_time, status from v$instance;

INSTANCE_NAME    STARTUP_T STATUS
---------------- --------- ------------
dba              06-OCT-25 MOUNTED

SQL>  alter database open;

Database altered.

SQL>  select * from v$sga;

NAME                      VALUE     CON_ID
-------------------- ---------- ----------
Fixed Size             12816296          0
Variable Size        1543503872          0
Database Buffers     7381975040          0
Redo Buffers           20738048          0

SQL> show sga;

Total System Global Area 8959033256 bytes
Fixed Size                 12816296 bytes
Variable Size            1543503872 bytes
Database Buffers         7381975040 bytes
Redo Buffers               20738048 bytes
SQL>  desc v$process;
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 ADDR                                               RAW(8)
 PID                                                NUMBER
 SOSID                                              VARCHAR2(24)
 SPID                                               VARCHAR2(24)
 STID                                               VARCHAR2(24)
 EXECUTION_TYPE                                     VARCHAR2(20)
 PNAME                                              VARCHAR2(5)
 USERNAME                                           VARCHAR2(15)
 SERIAL#                                            NUMBER
 TERMINAL                                           VARCHAR2(16)
 PROGRAM                                            VARCHAR2(64)
 TRACEID                                            VARCHAR2(255)
 TRACEFILE                                          VARCHAR2(513)
 BACKGROUND                                         VARCHAR2(1)
 LATCHWAIT                                          VARCHAR2(16)
 LATCHSPIN                                          VARCHAR2(16)
 PGA_USED_MEM                                       NUMBER
 PGA_ALLOC_MEM                                      NUMBER
 PGA_FREEABLE_MEM                                   NUMBER
 PGA_MAX_MEM                                        NUMBER
 NUMA_DEFAULT                                       NUMBER
 NUMA_CURR                                          NUMBER
 CPU_USED                                           NUMBER
 CON_ID                                             NUMBER

SQL> select pname, username, PGA_USED_MEM from v$process;

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
                                 0
PMON  OracleServiceDB      2072658
CLMN  OracleServiceDB      2072658
PSP0  OracleServiceDB      2052850
VKTM  OracleServiceDB      2049170
GEN0  OracleServiceDB      2087922
MMAN  OracleServiceDB      2052850
VKRM  OracleServiceDB      2052946
GEN1  OracleServiceDB      2053842
DIAG  OracleServiceDB      2049082
DBRM  OracleServiceDB      3736834

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
SVCB  OracleServiceDB      2163546
PMAN  OracleServiceDB      2055482
DIA0  OracleServiceDB     10687594
DBW0  OracleServiceDB      8348418
DBW1  OracleServiceDB      8348122
LGWR  OracleServiceDB      2236458
CKPT  OracleServiceDB      2095250
LG00  OracleServiceDB      1916282
SMON  OracleServiceDB      2165522
LG01  OracleServiceDB      1916282
SMCO  OracleServiceDB      2052946

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
RECO  OracleServiceDB      2611346
W000  OracleServiceDB      1919754
LREG  OracleServiceDB      3351842
W001  OracleServiceDB      1919754
PXMN  OracleServiceDB      2052850
      OracleServiceDB      6974810
MMON  OracleServiceDB      6804594
MMNL  OracleServiceDB      2070994
D000  OracleServiceDB      2270714
S000  OracleServiceDB      1570850
TMON  OracleServiceDB      2052850

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
M000  OracleServiceDB      3038170
TT00  OracleServiceDB     19171186
TT01  OracleServiceDB      1915978
TT02  OracleServiceDB      1915978
AQPC  OracleServiceDB      2054922
W002  OracleServiceDB      1915978
P000  OracleServiceDB      1558010
P001  OracleServiceDB      1558010
P002  OracleServiceDB      1558010
P003  OracleServiceDB      1558010
P004  OracleServiceDB      1558010

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
P005  OracleServiceDB      1558010
P006  OracleServiceDB      1558010
P007  OracleServiceDB      1558010
P008  OracleServiceDB      1558010
P009  OracleServiceDB      1558010
P00A  OracleServiceDB      1558010
P00B  OracleServiceDB      1558010
P00C  OracleServiceDB      1558010
P00D  OracleServiceDB      1558010
P00E  OracleServiceDB      1558010
P00F  OracleServiceDB      1558010

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
P00G  OracleServiceDB      1558010
P00H  OracleServiceDB      1558010
P00I  OracleServiceDB      1558010
P00J  OracleServiceDB      1558010
P00K  OracleServiceDB      1558010
P00L  OracleServiceDB      1558010
P00M  OracleServiceDB      1558010
P00N  OracleServiceDB      1558010
P00O  OracleServiceDB      1558010
P00P  OracleServiceDB      1558010
P00Q  OracleServiceDB      1558010

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
P00R  OracleServiceDB      1558010
P00S  OracleServiceDB      1558010
P00T  OracleServiceDB      1558010
CJQ0  OracleServiceDB      3340778
P00U  OracleServiceDB      1558010
P00V  OracleServiceDB      1558010
W003  OracleServiceDB      1915978
J000  OracleServiceDB      2090170
W004  OracleServiceDB      1982370
M001  OracleServiceDB      2842074
M002  OracleServiceDB      2528722

PNAME USERNAME        PGA_USED_MEM
----- --------------- ------------
M003  OracleServiceDB      2050266
QM02  OracleServiceDB      1921730
M004  OracleServiceDB      1916138
J001  OracleServiceDB      1915978
Q002  OracleServiceDB      3247058
Q003  OracleServiceDB      2121922

83 rows selected.

SQL> spool off
```
