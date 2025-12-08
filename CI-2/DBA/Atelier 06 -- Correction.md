# Atelier 06 - Rôle & profil

## 1. Se connectez en tant que SYS, par la suite, affichez la structure de la vue dba_users et dba_roles

```sh
C:\Users\rabraghib> sqlplus / as sysdba
```

```sh
SQL> DESC dba_users;
SQL> DESC dba_roles;
```

## 2. A partir la vue dba_users, afficher le nom et l'état de chaque utilisateur (username, account_status)

```sh
SQL> SELECT username, account_status FROM dba_users;

USERNAME                                ACCOUNT_STATUS
--------------------------------------- --------------------------------
SYS                                     OPEN
SYSTEM                                  OPEN
XS$NULL                                 EXPIRED & LOCKED
OJVMSYS                                 LOCKED
LBACSYS                                 LOCKED
OUTLN                                   LOCKED
SYS$UMF                                 LOCKED
DBSNMP                                  LOCKED
APPQOSSYS                               LOCKED
DBSFWUSER                               LOCKED
GGSYS                                   LOCKED
ANONYMOUS                               EXPIRED & LOCKED
CTXSYS                                  EXPIRED & LOCKED
DVSYS                                   LOCKED
DVF                                     LOCKED
GSMADMIN_INTERNAL                       LOCKED
MDSYS                                   LOCKED
OLAPSYS                                 LOCKED
XDB                                     LOCKED
WMSYS                                   LOCKED
GSMCATUSER                              LOCKED
MDDATA                                  LOCKED
SYSBACKUP                               LOCKED
REMOTE_SCHEDULER_AGENT                  LOCKED
GSMUSER                                 LOCKED
SYSRAC                                  LOCKED
GSMROOTUSER                             LOCKED
SI_INFORMTN_SCHEMA                      LOCKED
AUDSYS                                  LOCKED
DIP                                     LOCKED
ORDPLUGINS                              LOCKED
SYSKM                                   LOCKED
ORDDATA                                 LOCKED
ORACLE_OCM                              LOCKED
SYSDG                                   LOCKED
ORDSYS                                  LOCKED

36 rows selected.
```

## 3. Affichez les noms des rôles par défaut de votre base de données?

```sh
SQL> SELECT role FROM dba_roles;

ROLE
--------------------------------------------------------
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

## 4. Créez deux utilisateurs avec les informations suivantes: u1/u1 et u2/u2

```sh
SQL> CREATE USER u1 IDENTIFIED BY u1;

User created.
```

```sh
SQL> CREATE USER u2 IDENTIFIED BY u2;

User created.
```

## 5. Créez un rôle r1?

```sh
SQL> CREATE ROLE r1;

Role created.
```

## 6. Donnez les rôles connect et resource à r1, puis affectez r1 à u1?

```sh
SQL> GRANT connect, resource TO r1;

Grant succeeded.
```

```sh
SQL> GRANT r1 TO u1;

Grant succeeded.
```

## 7. Affectez les rôles connect et resource à u2?

```sh
SQL> GRANT connect, resource TO u2;

Grant succeeded.
```

## 8. Essayez de se connecter en tant que u1 puis en tant que u2? par la suite comparez les résultats avec les conclusions de l'atelier précédant?

```sh
SQL> CONNECT u1/u1;
Connected.
```

```sh
SQL> CONNECT u2/u2;
Connected.
```

**Comparaison:** Contrairement à l'atelier précédent où il fallait accorder `CREATE SESSION` manuellement, ici l'utilisateur hérite ce privilège automatiquement via le rôle `CONNECT`. `u1` l'a hérité via `r1`, et `u2` directement.

## 9. En tant que SYS, supprimer le rôle r1? puis essayez de se connecter en tant que u1? que constatez-vous?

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

**Constat:** La suppression du rôle `r1` révoque immédiatement tous les privilèges associés pour les utilisateurs qui le détenaient.

## 10. Affichez la structure de la table système dba_profiles?

```sh
SQL> CONNECT / as sysdba;
Connected.
```

```sh
SQL> DESC dba_profiles;
 Name                        Null?    Type
 --------------------------- -------- -----------------------------
 PROFILE                     NOT NULL VARCHAR2(128)
 RESOURCE_NAME               NOT NULL VARCHAR2(32)
 RESOURCE_TYPE                        VARCHAR2(8)
 LIMIT                                VARCHAR2(128)
 COMMON                               VARCHAR2(3)
 INHERITED                            VARCHAR2(3)
 IMPLICIT                             VARCHAR2(3)
```

## 11. En se basant sur la structure de dba_profiles, affichez les noms de profils de votre base de données?

```sh
SQL> SELECT DISTINCT profile FROM dba_profiles;

PROFILE
------------------------------------------------------
DEFAULT
ORA_STIG_PROFILE
```

## 12. Affichez les ressources de profils sans répétition et expliquez l'intérêt de chaque ressource?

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

**Explications:** (Voir le cours pour plus de détails)

- **SESSIONS_PER_USER**: Nombre maximum de sessions simultanées par utilisateur.
- **FAILED_LOGIN_ATTEMPTS**: Nombre d'échecs de mot de passe avant verrouillage du compte.
- **PASSWORD_LOCK_TIME**: Durée de verrouillage du compte après échecs.
- **PASSWORD_LIFE_TIME**: Durée de validité du mot de passe (en jours) avant expiration.
- **IDLE_TIME**: Temps maximum d'inactivité avant déconnexion automatique.
- **CONNECT_TIME**: Durée totale maximale d'une session.
- **CPU_PER_SESSION**: Temps CPU maximum alloué par session.

## 13. Créez un profil p1 avec les caractéristiques suivantes:

```sh
SQL> CREATE PROFILE p1 LIMIT
  2    FAILED_LOGIN_ATTEMPTS 1
  3    PASSWORD_LOCK_TIME 5/1440;

Profile created.
```

## 14. Créez un utilisateur u3/u3 en l'assignant le profil p1?

```sh
SQL> CREATE USER u3 IDENTIFIED BY u3 PROFILE p1;

User created.
```

## 15. Affectez les rôles connect et resource à u3?

```sh
SQL> GRANT connect, resource TO u3;

Grant succeeded.
```

## 16. Essayez deux fois à se connecter en tant u3 avec un mot de passe erroné, que constatez-vous?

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

**Constat:** Le compte est verrouillé (`ORA-28000`) après la tentative erronée, respectant la limite `FAILED_LOGIN_ATTEMPTS 1` définie dans le profil `p1`.

## 17. Supprimez le profil p1, puis vérifiez le profil de u3?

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

USERNAME                 PROFILE
------------------------ ---------------------------------------------
U3                       DEFAULT
```

**Constat:** La suppression du profil `p1` (avec CASCADE) a automatiquement basculé l'utilisateur `u3` vers le profil `DEFAULT`.

## 18. Créez un profil p2 avec les caractéristiques suivantes:

```sh
SQL> CREATE PROFILE p2 LIMIT
  2      SESSIONS_PER_USER 1
  3      CONNECT_TIME 2;

Profile created.
```

## 19. Exécutez la commande suivante:

```sh
SQL> ALTER SYSTEM SET RESOURCE_LIMIT=TRUE SCOPE=BOTH;

System altered.
```

## 20. Créez un utilisateur u4/u4 en l'assignant le profil p2? donnez à u4 les rôles connect et resource?

```sh
SQL> CREATE USER u4 IDENTIFIED BY u4 PROFILE p2;

User created.
```

```sh
SQL> GRANT connect, resource TO u4;

Grant succeeded.
```

## 21. Ouvrez une session en tant que u4? Que constatez-vous?

```sh
SQL> CONNECT u4/u4;
Connected.
```

**Constat:** La connexion réussit (1ère session active).

## 22. Gardez la première session et veuillez ouvrir une autre console SQLplus pour se connectez en tant que u4? Que constatez-vous?

```sh
SQL> CONNECT u4/u4;
ERROR:
ORA-02391: exceeded simultaneous SESSIONS_PER_USER limit


Warning: You are no longer connected to ORACLE.
```

**Constat:** La connexion échoue (`ORA-02391`). Le quota de sessions (`SESSIONS_PER_USER 1`) est atteint et appliqué.

## 23. En tant que SYS, Exécutez la commande suivante:

```sh
SQL> CONNECT / as sysdba;
Connected.
```

```sh
SQL> ALTER SYSTEM SET RESOURCE_LIMIT=FALSE SCOPE=BOTH;

System altered.
```

## 24. Par suite, refaire les questions 21 et 22? Que constatez-vous?

```sh
SQL> CONNECT u4/u4;
Connected.
```

```sh
SQL> CONNECT u4/u4;
Connected.
```

**Constat:** Les deux sessions s'ouvrent simultanément. Le paramètre `RESOURCE_LIMIT=FALSE` désactive les limitations de ressources noyau (comme le nombre de sessions), rendant le profil inopérant sur ces critères.

## 25. Supprimez le profil p2, puis vérifiez le profil de u4?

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
------------------------------------------------------
DEFAULT
```

**Constat:** Comme pour `u3`, l'utilisateur `u4` est repassé sous le profil `DEFAULT` après la suppression de `p2`.
