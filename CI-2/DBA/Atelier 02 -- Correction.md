# Atelier 02 - Log File

## 1. Afficher les structures des vues système v$log et v$logfile

```sh
SQL> DESC v$log;
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 GROUP#                                             NUMBER
 THREAD#                                            NUMBER
 SEQUENCE#                                          NUMBER
 BYTES                                              NUMBER
 BLOCKSIZE                                          NUMBER
 MEMBERS                                            NUMBER
 ARCHIVED                                           VARCHAR2(3)
 STATUS                                             VARCHAR2(16)
 FIRST_CHANGE#                                      NUMBER
 FIRST_TIME                                         DATE
 NEXT_CHANGE#                                       NUMBER
 NEXT_TIME                                          DATE
 CON_ID                                             NUMBER
```

```sh
SQL> DESC v$logfile;
 Name                                      Null?    Type
 ----------------------------------------- -------- ----------------------------
 GROUP#                                             NUMBER
 STATUS                                             VARCHAR2(7)
 TYPE                                               VARCHAR2(7)
 MEMBER                                             VARCHAR2(513)
 IS_RECOVERY_DEST_FILE                              VARCHAR2(3)
 CON_ID                                             NUMBER
```

## 2. A partir de la vue système v$log, Affichez le nom, l'état de chaque groupe de journalisation ?

```sh
SQL> SELECT group#, status FROM v$log;

    GROUP# STATUS
---------- ----------------
         1 INACTIVE
         2 INACTIVE
         3 CURRENT
```

## 3. Basculer entre les groupes et vérifiez le résultat via la vue système v$log?

```sh
SQL> ALTER SYSTEM SWITCH LOGFILE;

System altered.
```

```sh
SQL> SELECT group#, status FROM v$log;

    GROUP# STATUS
---------- ----------------
         1 CURRENT
         2 INACTIVE
         3 ACTIVE
```

## 4. Affichez les fichiers de journalisation depuis la vue système v$logfile?

```sh
SQL> SELECT group#, member, status FROM v$logfile;

    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
STATUS
-------
         3
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_3_NG5WJLKP_.LOG


         3
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_3_NG5WJLS5_.LOG


    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
STATUS
-------

         2
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_2_NG5WJLK6_.LOG


         2
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_2_NG5WJLRK_.LOG

    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
STATUS
-------


         1
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_1_NG5WJLJR_.LOG


         1

    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
STATUS
-------
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_1_NG5WJLQZ_.LOG



6 rows selected.
```

## 5. Créer un répertoire nommé log sur la partition C:\ou D:\

```sh
C:\Users\rabraghib> mkdir D:/GitHub/Study/S7/DBA/log
```

## 6. Ajoutez un groupe de journalisation nommé 4 avec un seul membre log41.log dans le répertoire log et vérifiez le résultat ?

```sh
SQL> ALTER DATABASE ADD LOGFILE GROUP 4 ('D:\GitHub\Study\S7\DBA\log\log41.log') SIZE 10M;

Database altered.
```

```sh
SQL> SELECT group#, member FROM v$logfile;

    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         3
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_3_NG5WJLKP_.LOG

         3
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_3_NG5WJLS5_.LOG

         2
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_2_NG5WJLK6_.LOG


    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         2
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_2_NG5WJLRK_.LOG

         1
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_1_NG5WJLJR_.LOG

         1
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_1_NG5WJLQZ_.LOG


    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         4
D:\GITHUB\STUDY\S7\DBA\LOG\LOG41.LOG


7 rows selected.
```

## 7. En respectant les conventions d'appellations ci-dessous, ajoutez un membre à chaque groupe de fichiers de journalisation de votre base de données dans le répertoire log, puis vérifiez le résultat:

```sh
SQL> ALTER DATABASE ADD LOGFILE MEMBER 'D:\GitHub\Study\S7\DBA\log\log12.log' TO GROUP 1;

Database altered.
```

```sh
SQL> ALTER DATABASE ADD LOGFILE MEMBER 'D:\GitHub\Study\S7\DBA\log\log22.log' TO GROUP 2;

Database altered.
```

```sh
SQL> ALTER DATABASE ADD LOGFILE MEMBER 'D:\GitHub\Study\S7\DBA\log\log42.log' TO GROUP 4;

Database altered.
```

```sh
SQL> SELECT group#, member FROM v$logfile;

    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         3
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_3_NG5WJLKP_.LOG

         3
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_3_NG5WJLS5_.LOG

         2
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_2_NG5WJLK6_.LOG


    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         2
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_2_NG5WJLRK_.LOG

         1
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_1_NG5WJLJR_.LOG

         1
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_1_NG5WJLQZ_.LOG


    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         4
D:\GITHUB\STUDY\S7\DBA\LOG\LOG41.LOG

         1
D:\GITHUB\STUDY\S7\DBA\LOG\LOG12.LOG

         2
D:\GITHUB\STUDY\S7\DBA\LOG\LOG22.LOG


    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         4
D:\GITHUB\STUDY\S7\DBA\LOG\LOG42.LOG


10 rows selected.
```

## 8. Essayez de supprimer le membre log41.log que se passe-t-il ?

```sh
SQL> ALTER DATABASE DROP LOGFILE MEMBER 'D:\GitHub\Study\S7\DBA\log\log41.log';
ALTER DATABASE DROP LOGFILE MEMBER 'D:\GitHub\Study\S7\DBA\log\log41.log'
*
ERROR at line 1:
ORA-00362: member is required to form a valid logfile in group 4
ORA-01517: log member: 'D:\GitHub\Study\S7\DBA\log\log41.log'
```

**Explication:** L'opération échoue car `log41.log` est le **seul membre** du groupe 4. Oracle exige qu'un groupe de journalisation contienne au moins un membre valide; il est donc impossible de supprimer le dernier fichier restant d'un groupe.

## 9. Supprimer le membre log42.log? et vérifiez le résultat ?

```sh
SQL> ALTER DATABASE DROP LOGFILE MEMBER 'D:\GitHub\Study\S7\DBA\log\log42.log';

Database altered.
```

```sh
SQL> SELECT group#, member FROM v$logfile;

    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         3
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_3_NG5WJLKP_.LOG

         3
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_3_NG5WJLS5_.LOG

         2
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_2_NG5WJLK6_.LOG


    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         2
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_2_NG5WJLRK_.LOG

         1
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\ONLINELOG\O1_MF_1_NG5WJLJR_.LOG

         1
C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\ONLINELOG\O1_MF_1_NG5WJLQZ_.LOG


    GROUP#
----------
MEMBER
--------------------------------------------------------------------------------
         4
D:\GITHUB\STUDY\S7\DBA\LOG\LOG41.LOG

         1
D:\GITHUB\STUDY\S7\DBA\LOG\LOG12.LOG

         2
D:\GITHUB\STUDY\S7\DBA\LOG\LOG22.LOG


9 rows selected.
```

## 10. Exécutez puis expliquez la requête suivante:

```sh
SQL> SELECT log_mode FROM v$database;

LOG_MODE
------------
NOARCHIVELOG
```

**Explication:** Aucune archive historique. Les fichiers Redo Log sont écrasés de manière circulaire une fois pleins, sans être sauvegardés.

## 11. Citez la différence entre le mode Archivelog et noArchivelog?

- **NOARCHIVELOG:** Les fichiers Redo Log en ligne sont écrasés par les nouvelles données dès qu'ils sont pleins et que le checkpoint est terminé. Il n'y a pas d'historique des transactions passées au-delà des logs actifs. En cas de crash disque, on ne peut restaurer que la dernière sauvegarde complète (perte de données entre la sauvegarde et le crash).
- **ARCHIVELOG:** Avant qu'un fichier Redo Log en ligne ne soit écrasé, une copie (archive) est automatiquement créée. Ces archives permettent de rejouer toutes les transactions passées. Cela permet une récupération complète jusqu'à l'instant de la panne (Point-in-Time Recovery).

## 12. Comment rendre une base de données en mode ARCHIVLELOG? (étape par étape)

```sh
SQL> SHUTDOWN IMMEDIATE;
Database closed.
Database dismounted.
ORACLE instance shut down.
```

```sh
SQL> STARTUP MOUNT;
ORACLE instance started.

Total System Global Area 8959033256 bytes
Fixed Size                 12816296 bytes
Variable Size            1543503872 bytes
Database Buffers         7381975040 bytes
Redo Buffers               20738048 bytes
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

```sh
SQL> SELECT log_mode FROM v$database;

LOG_MODE
------------
ARCHIVELOG
```
