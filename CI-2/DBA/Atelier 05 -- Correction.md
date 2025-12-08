# Atelier 05 - Utilisateurs privilégiés

```sh
SQL> DESC DBA_USERS;
 Name                                                                                                                                                                          Null?    Type
 ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- -------- --------------------------------------------------------------------------------------------------------------------
 USERNAME                                                                                                                                                                      NOT NULL VARCHAR2(128)
 USER_ID                                                                                                                                                                       NOT NULL NUMBER
 PASSWORD                                                                                                                                                                               VARCHAR2(4000)
 ACCOUNT_STATUS                                                                                                                                                                NOT NULL VARCHAR2(32)
 LOCK_DATE                                                                                                                                                                              DATE
 EXPIRY_DATE                                                                                                                                                                            DATE
 DEFAULT_TABLESPACE                                                                                                                                                            NOT NULL VARCHAR2(30)
 TEMPORARY_TABLESPACE                                                                                                                                                          NOT NULL VARCHAR2(30)
 LOCAL_TEMP_TABLESPACE                                                                                                                                                                  VARCHAR2(30)
 CREATED                                                                                                                                                                       NOT NULL DATE
 PROFILE                                                                                                                                                                       NOT NULL VARCHAR2(128)
 INITIAL_RSRC_CONSUMER_GROUP                                                                                                                                                            VARCHAR2(128)
 EXTERNAL_NAME                                                                                                                                                                          VARCHAR2(4000)
 PASSWORD_VERSIONS                                                                                                                                                                      VARCHAR2(17)
 EDITIONS_ENABLED                                                                                                                                                                       VARCHAR2(1)
 AUTHENTICATION_TYPE                                                                                                                                                                    VARCHAR2(8)
 PROXY_ONLY_CONNECT                                                                                                                                                                     VARCHAR2(1)
 COMMON                                                                                                                                                                                 VARCHAR2(3)
 LAST_LOGIN                                                                                                                                                                             TIMESTAMP(9) WITH TIME ZONE
 ORACLE_MAINTAINED                                                                                                                                                                      VARCHAR2(1)
 INHERITED                                                                                                                                                                              VARCHAR2(3)
 DEFAULT_COLLATION                                                                                                                                                                      VARCHAR2(100)
 IMPLICIT                                                                                                                                                                               VARCHAR2(3)
 ALL_SHARD                                                                                                                                                                              VARCHAR2(3)
 PASSWORD_CHANGE_DATE                                                                                                                                                                   DATE
```

```sh
SQL> SELECT username, account_status FROM DBA_USERS;

USERNAME                                                                                                                         ACCOUNT_STATUS
-------------------------------------------------------------------------------------------------------------------------------- --------------------------------
SYS                                                                                                                              OPEN
SYSTEM                                                                                                                           OPEN
XS$NULL                                                                                                                          EXPIRED & LOCKED
OJVMSYS                                                                                                                          LOCKED
LBACSYS                                                                                                                          LOCKED
OUTLN                                                                                                                            LOCKED
SYS$UMF                                                                                                                          LOCKED
DBSNMP                                                                                                                           LOCKED
APPQOSSYS                                                                                                                        LOCKED
DBSFWUSER                                                                                                                        LOCKED
GGSYS                                                                                                                            LOCKED
ANONYMOUS                                                                                                                        EXPIRED & LOCKED
CTXSYS                                                                                                                           EXPIRED & LOCKED
DVSYS                                                                                                                            LOCKED
DVF                                                                                                                              LOCKED
GSMADMIN_INTERNAL                                                                                                                LOCKED
MDSYS                                                                                                                            LOCKED
OLAPSYS                                                                                                                          LOCKED
XDB                                                                                                                              LOCKED
WMSYS                                                                                                                            LOCKED
GSMCATUSER                                                                                                                       LOCKED
U4                                                                                                                               OPEN
MDDATA                                                                                                                           LOCKED
SYSBACKUP                                                                                                                        LOCKED
REMOTE_SCHEDULER_AGENT                                                                                                           LOCKED
GSMUSER                                                                                                                          LOCKED
SYSRAC                                                                                                                           LOCKED
GSMROOTUSER                                                                                                                      LOCKED
SI_INFORMTN_SCHEMA                                                                                                               LOCKED
U1                                                                                                                               OPEN
AUDSYS                                                                                                                           LOCKED
DIP                                                                                                                              LOCKED
ORDPLUGINS                                                                                                                       LOCKED
SYSKM                                                                                                                            LOCKED
ORDDATA                                                                                                                          LOCKED
ORACLE_OCM                                                                                                                       LOCKED
U2                                                                                                                               OPEN
U3                                                                                                                               LOCKED(TIMED)
SYSDG                                                                                                                            LOCKED
ORDSYS                                                                                                                           LOCKED

40 rows selected.
```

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

```sh
SQL> SELECT username, account_status, CREATED, DEFAULT_TABLESPACE FROM dba_users WHERE username = 'RAMI'
  2  ;

USERNAME             ACCOUNT_STATUS                   CREATED   DEFAULT_TABLESPACE
-------------------- -------------------------------- --------- ------------------------------
RAMI                 OPEN                             19-OCT-25 USERS
```

```sh
SQL> CONNECT rami/ok;
ERROR:
ORA-01045: user RAMI lacks CREATE SESSION privilege; logon denied


Warning: You are no longer connected to ORACLE.
```

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> GRANT CREATE SESSION TO RAMI;

Grant succeeded.
```

```sh
SQL> CONNECT rami/ok;
Connected.
```

```sh
SQL> GRANT CREATE SESSION TO U5;
GRANT CREATE SESSION TO U5
*
ERROR at line 1:
ORA-01031: insufficient privileges
```

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> GRANT CREATE SESSION TO RAMI  WITH ADMIN OPTION;

Grant succeeded.
```

```sh
SQL> CONNECT RAMI/ok;
Connected.
```

```sh
SQL> GRANT CREATE SESSION TO U5;

Grant succeeded.
```

```sh
SQL> CONNECT U5/ok;
Connected.
```

```sh
SQL> ALTER USER U5 IDENTIFIED BY test;

User altered.
```

```sh
SQL> CONNECT U5/test;
Connected.
```

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> GRANT CREATE TABLE TO RAMI;

Grant succeeded.
```

```sh
SQL> CONNECT rami/ok;
Connected.
```

```sh
SQL> CREATE TABLE employe (code number(2));

Table created.
```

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

```sh
SQL> SELECT bytes FROM user_segments WHERE segment_name = 'EMPLOYE';

no rows selected
```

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

```sh
SQL> SELECT segment_name, segment_type, extents FROM dba_segments WHERE segment_name = 'EMPLOYE';
SELECT segment_name, segment_type, extents FROM dba_segments WHERE segment_name = 'EMPLOYE'
                                                *
ERROR at line 1:
ORA-00942: table or view does not exist

```

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> SELECT segment_name, segment_type, extents FROM dba_segments WHERE segment_name = 'EMPLOYE';

SEGMENT_NAME                                                                                                                     SEGMENT_TYPE          EXTENTS
-------------------------------------------------------------------------------------------------------------------------------- ------------------ ----------
EMPLOYE                                                                                                                          TABLE                       1
```

```sh
SQL> SELECT tablespace_name, bytes / 1024 / 1024 AS size_mb FROM dba_data_files WHERE tablespace_name = 'USERS';

TABLESPACE_NAME                   SIZE_MB
------------------------------ ----------
USERS                                   5
```

```sh
SQL> SELECT username, tablespace_name, bytes / 1024 / 1024 allocated_mb FROM dba_ts_quotas WHERE username = 'RAMI'
  2  ;

USERNAME             TABLESPACE_NAME                ALLOCATED_MB
-------------------- ------------------------------ ------------
RAMI                 USERS                                 .0625
```

```sh
SQL> SELECT username, tablespace_name, bytes / 1024 / 1024 allocated_mb FROM dba_ts_quotas WHERE username = 'RAMI' GROUP BY username, tablespace_name;
SELECT username, tablespace_name, bytes / 1024 / 1024 allocated_mb FROM dba_ts_quotas WHERE username = 'RAMI' GROUP BY username, tablespace_name
                                  *
ERROR at line 1:
ORA-00979: not a GROUP BY expression

```

```sh
SQL> SELECT username, tablespace_name, bytes / 1024 / 1024 allocated_mb FROM dba_ts_quotasWHERE username = 'RAMI' GROUP BY username, tablespace_name;
SELECT username, tablespace_name, bytes / 1024 / 1024 allocated_mb FROM dba_ts_quotasWHERE username = 'RAMI' GROUP BY username, tablespace_name
                                                                                                    *
ERROR at line 1:
ORA-00933: SQL command not properly ended

```

```sh
SQL> SELECT username, tablespace_name, bytes / 1024 / 1024 allocated_mb FROM dba_ts_quotasWHERE username = 'RAMI' GROUP BY username, tablespace_name;
SELECT username, tablespace_name, bytes / 1024 / 1024 allocated_mb FROM dba_ts_quotasWHERE username = 'RAMI' GROUP BY username, tablespace_name
                                                                                                    *
ERROR at line 1:
ORA-00933: SQL command not properly ended

```

```sh
SQL> SELECT username, tablespace_name, bytes / 1024 / 1024 allocated_mb FROM dba_ts_quotas
  2  WHERE username = 'RAMI'
  3  GROUP BY username, tablespace_name;
SELECT username, tablespace_name, bytes / 1024 / 1024 allocated_mb FROM dba_ts_quotas
                                  *
ERROR at line 1:
ORA-00979: not a GROUP BY expression

```

```sh
SQL> SELECT username, tablespace_name, SUM(bytes) / 1024 / 1024 allocated_mb FROM dba_ts_quotas
  2  WHERE username = 'RAMI'
  3  GROUP BY username, tablespace_name;

USERNAME             TABLESPACE_NAME                ALLOCATED_MB
-------------------- ------------------------------ ------------
RAMI                 USERS                                 .0625
```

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

```sh
SQL> CONNECT / AS SYSDBA;
Connected.
```

```sh
SQL> DROP USER RAMI CASCADE;

User dropped.
```

```sh
SQL> spool off;
```
