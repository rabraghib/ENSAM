# Atelier 06 - Rôle & profil

```sh
SQL> SELECT username, account_status FROM dba_users;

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
MDDATA                                                                                                                           LOCKED
SYSBACKUP                                                                                                                        LOCKED
REMOTE_SCHEDULER_AGENT                                                                                                           LOCKED
GSMUSER                                                                                                                          LOCKED
SYSRAC                                                                                                                           LOCKED
GSMROOTUSER                                                                                                                      LOCKED
SI_INFORMTN_SCHEMA                                                                                                               LOCKED
AUDSYS                                                                                                                           LOCKED
DIP                                                                                                                              LOCKED
ORDPLUGINS                                                                                                                       LOCKED
SYSKM                                                                                                                            LOCKED
ORDDATA                                                                                                                          LOCKED
ORACLE_OCM                                                                                                                       LOCKED
SYSDG                                                                                                                            LOCKED
ORDSYS                                                                                                                           LOCKED

36 rows selected.
```

```sh
SQL> SELECT role FROM dba_roles;

ROLE
--------------------------------------------------------------------------------------------------------------------------------
CONNECT
RESOURCE
DBA
PDB_DBA
AUDIT_ADMIN
AUDIT_VIEWER
SELECT_CATALOG_ROLE
EXECUTE_CATALOG_ROLE
CAPTURE_ADMIN
EXP_FULL_DATABASE
IMP_FULL_DATABASE
CDB_DBA
APPLICATION_TRACE_VIEWER
LOGSTDBY_ADMINISTRATOR
DBFS_ROLE
GSMUSER_ROLE
GSMROOTUSER_ROLE
AQ_ADMINISTRATOR_ROLE
AQ_USER_ROLE
DATAPUMP_EXP_FULL_DATABASE
DATAPUMP_IMP_FULL_DATABASE
ADM_PARALLEL_EXECUTE_TASK
PROVISIONER
XS_SESSION_ADMIN
XS_NAMESPACE_ADMIN
XS_CACHE_ADMIN
XS_CONNECT
OEM_MONITOR
GATHER_SYSTEM_STATISTICS
OPTIMIZER_PROCESSING_RATE
DBMS_MDX_INTERNAL
BDSQL_ADMIN
BDSQL_USER
RECOVERY_CATALOG_OWNER
RECOVERY_CATALOG_OWNER_VPD
RECOVERY_CATALOG_USER
EM_EXPRESS_BASIC
EM_EXPRESS_ALL
SYSUMF_ROLE
SCHEDULER_ADMIN
HS_ADMIN_SELECT_ROLE
HS_ADMIN_EXECUTE_ROLE
HS_ADMIN_ROLE
GLOBAL_AQ_USER_ROLE
OEM_ADVISOR
JAVAUSERPRIV
GSMADMIN_ROLE
GSM_POOLADMIN_ROLE
GDS_CATALOG_SELECT
GGSYS_ROLE
XDBADMIN
XDB_SET_INVOKER
AUTHENTICATEDUSER
XDB_WEBSERVICES
XDB_WEBSERVICES_WITH_PUBLIC
XDB_WEBSERVICES_OVER_HTTP
SODA_APP
DATAPATCH_ROLE
WM_ADMIN_ROLE
JAVAIDPRIV
JAVASYSPRIV
JAVADEBUGPRIV
EJBCLIENT
JMXSERVER
DBJAVASCRIPT
JAVA_ADMIN
CTXAPP
ORDADMIN
OLAP_XS_ADMIN
OLAP_DBA
OLAP_USER
DV_SECANALYST
RDFCTX_ADMIN
LBAC_DBA
DV_REALM_OWNER
DV_MONITOR
DV_ADMIN
DV_OWNER
DV_ACCTMGR
DV_PUBLIC
DV_PATCH_ADMIN
DV_STREAMS_ADMIN
DV_GOLDENGATE_ADMIN
DV_XSTREAM_ADMIN
DV_GOLDENGATE_REDO_ACCESS
DV_AUDIT_CLEANUP
DV_DATAPUMP_NETWORK_LINK
DV_POLICY_OWNER
DV_REALM_RESOURCE

89 rows selected.
```

```sh
SQL> CREATE USER u1 IDENTIFIED BY u1;

User created.
```

```sh
SQL> CREATE USER u2 IDENTIFIED BY u2;

User created.
```

```sh
SQL> CREATE ROLE r1;

Role created.
```

```sh
SQL> GRANT connect, resource TO r1;

Grant succeeded.
```

```sh
SQL> GRANT r1 TO u1;

Grant succeeded.
```

```sh
SQL> GRANT connect, resource TO u2;

Grant succeeded.
```

```sh
SQL> CONNECT u1/u1;
Connected.
```

```sh
SQL> CONNECT u2/u2;
Connected.
```

```sh
SQL> CONNECT / as sysdba;
Connected.
```

```sh
SQL> DROP ROLE r1;

Role dropped.
```

```sh
SQL> CONNECT u1/u1;
ERROR:
ORA-01045: user U1 lacks CREATE SESSION privilege; logon denied


Warning: You are no longer connected to ORACLE.
```

```sh
SQL> DESC dba_profiles;
SP2-0640: Not connected
SP2-0641: "DESCRIBE" requires connection to server
```

```sh
SQL> CONNECT / as sysdba;
Connected.
```

```sh
SQL> DESC dba_profiles;
 Name                                                                                                                                                                          Null?    Type
 ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- -------- --------------------------------------------------------------------------------------------------------------------
 PROFILE                                                                                                                                                                       NOT NULL VARCHAR2(128)
 RESOURCE_NAME                                                                                                                                                                 NOT NULL VARCHAR2(32)
 RESOURCE_TYPE                                                                                                                                                                          VARCHAR2(8)
 LIMIT                                                                                                                                                                                  VARCHAR2(128)
 COMMON                                                                                                                                                                                 VARCHAR2(3)
 INHERITED                                                                                                                                                                              VARCHAR2(3)
 IMPLICIT                                                                                                                                                                               VARCHAR2(3)
```

```sh
SQL> SELECT profile FROM dba_profiles;

PROFILE
--------------------------------------------------------------------------------------------------------------------------------
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
DEFAULT
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE
ORA_STIG_PROFILE

34 rows selected.
```

```sh
SQL> SELECT DISTINCT profile FROM dba_profiles;

PROFILE
--------------------------------------------------------------------------------------------------------------------------------
DEFAULT
ORA_STIG_PROFILE
```

```sh
SQL> SELECT DISTINCT resource_name FROM dba_profiles;

RESOURCE_NAME
--------------------------------
CPU_PER_CALL
CONNECT_TIME
PASSWORD_LIFE_TIME
SESSIONS_PER_USER
IDLE_TIME
PRIVATE_SGA
PASSWORD_VERIFY_FUNCTION
CPU_PER_SESSION
PASSWORD_LOCK_TIME
LOGICAL_READS_PER_SESSION
FAILED_LOGIN_ATTEMPTS
PASSWORD_REUSE_TIME
COMPOSITE_LIMIT
PASSWORD_REUSE_MAX
LOGICAL_READS_PER_CALL
PASSWORD_GRACE_TIME
INACTIVE_ACCOUNT_TIME

17 rows selected.
```

```sh
SQL> CREATE PROFILE p1 LIMIT
  2    FAILED_LOGIN_ATTEMPTS 1
  3    PASSWORD_LOCK_TIME 5/1440;

Profile created.
```

```sh
SQL> CREATE USER u3 IDENTIFIED BY u3 PROFILE p1;

User created.
```

```sh
SQL> GRANT connect, resource TO u3;

Grant succeeded.
```

```sh
SQL> CONNECT u3/testErr;
ERROR:
ORA-01017: invalid username/password; logon denied


Warning: You are no longer connected to ORACLE.
```

```sh
SQL> CONNECT u3/testErr;
ERROR:
ORA-28000: The account is locked.
```

```sh
SQL> CONNECT / as sysdba;
Connected.
```

```sh
SQL> DROP PROFILE p1 CASCADE;

Profile dropped.
```

```sh
SQL> SELECT username, profile FROM dba_users WHERE username = 'U3';

USERNAME                                                                                                                         PROFILE
-------------------------------------------------------------------------------------------------------------------------------- --------------------------------------------------------------------------------------------------------------------------------
U3                                                                                                                               DEFAULT
```

```sh
SQL> CREATE PROFILE p2 LIMIT
  2      SESSIONS_PER_USER 1
  3      CONNECT_TIME 2;

Profile created.
```

```sh
SQL> ALTER SYSTEM SET RESOURCE_LIMIT=TRUE SCOPE=BOTH;

System altered.
```

```sh
SQL> CREATE USER u4 IDENTIFIED BY u4 PROFILE p2;

User created.
```

```sh
SQL> GRANT connect, resource TO u4;

Grant succeeded.
```

```sh
SQL> CONNECT u4/u4;
Connected.
```

```sh
SQL> SHOW USER;
USER is "U4"
```

```sh
SQL> SHOW USER;
USER is "U4"
```

```sh
SQL> CONNECT / as sysdba;
Connected.
```

```sh
SQL> CONNECT u4/u4;
ERROR:
ORA-02391: exceeded simultaneous SESSIONS_PER_USER limit


Warning: You are no longer connected to ORACLE.
```

```sh
SQL> CONNECT / as sysdba;
Connected.
```

```sh
SQL> ALTER SYSTEM SET RESOURCE_LIMIT=FALSE SCOPE=BOTH;

System altered.
```

```sh
SQL> CONNECT u4/u4;
Connected.
```

```sh
SQL> DROP PROFILE p2 CASCADE;
DROP PROFILE p2 CASCADE
*
ERROR at line 1:
ORA-01031: insufficient privileges
```

```sh
SQL> CONNECT / as sysdba;
Connected.
```

```sh
SQL> DROP PROFILE p2 CASCADE;

Profile dropped.
```

```sh
SQL> SELECT profile FROM dba_users WHERE username = 'U4';

PROFILE
--------------------------------------------------------------------------------------------------------------------------------
DEFAULT
```

```sh
SQL> spool off;
```
