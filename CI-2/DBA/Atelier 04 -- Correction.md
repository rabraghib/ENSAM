# Atelier 04 - Control File

```sh
SQL> SHOW PARAMETER spfile;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
spfile                               string      C:\ORACLE\PRODUCT\19C\DBHOME_1
                                                 \DATABASE\SPFILEDBA.ORA
```

```sh
SQL> SHOW PARAMETERS;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
DBFIPS_140                           boolean     FALSE
active_instance_count                integer
adg_account_info_tracking            string      LOCAL
adg_redirect_dml                     boolean     FALSE
allow_global_dblinks                 boolean     FALSE
allow_group_access_to_sga            boolean     FALSE
allow_rowid_column_type              boolean     FALSE
approx_for_aggregation               boolean     FALSE
approx_for_count_distinct            boolean     FALSE
approx_for_percentile                string      none
aq_tm_processes                      integer     1
archive_lag_target                   integer     0
asm_diskstring                       string
asm_preferred_read_failure_groups    string
audit_file_dest                      string      C:\ORACLE\APP\RABRAGHIB\ADMIN\
                                                 DBA\ADUMP
audit_sys_operations                 boolean     TRUE
audit_trail                          string      DB
autotask_max_active_pdbs             integer     2
awr_pdb_autoflush_enabled            boolean     FALSE
awr_pdb_max_parallel_slaves          integer     10
awr_snapshot_time_offset             integer     0
background_core_dump                 string      partial
background_dump_dest                 string      C:\ORACLE\PRODUCT\19C\DBHOME_1
                                                 \RDBMS\TRACE
backup_tape_io_slaves                boolean     FALSE
bitmap_merge_area_size               integer     1048576
blank_trimming                       boolean     FALSE
buffer_pool_keep                     string
buffer_pool_recycle                  string
cdb_cluster                          boolean     FALSE
cdb_cluster_name                     string
cell_offload_compaction              string      ADAPTIVE
cell_offload_decryption              boolean     TRUE
cell_offload_parameters              string
cell_offload_plan_display            string      AUTO
cell_offload_processing              boolean     TRUE
cell_offloadgroup_name               string
circuits                             integer
client_result_cache_lag              big integer 3000
client_result_cache_size             big integer 0
client_statistics_level              string      TYPICAL
clonedb                              boolean     FALSE
clonedb_dir                          string
cluster_database                     boolean     FALSE
cluster_database_instances           integer     1
cluster_interconnects                string
commit_logging                       string
commit_point_strength                integer     1
commit_wait                          string
commit_write                         string
common_user_prefix                   string      C##
compatible                           string      19.0.0
connection_brokers                   string      ((TYPE=DEDICATED)(BROKERS=1)),
                                                  ((TYPE=EMON)(BROKERS=1))
containers_parallel_degree           integer     65535
control_file_record_keep_time        integer     7
control_files                        string      C:\ORACLE\APP\RABRAGHIB\ORADAT
                                                 A\DBA\CONTROLFILE\O1_MF_NGSTRS
                                                 CM_.CTL, C:\ORACLE\APP\RABRAGH
                                                 IB\FAST_RECOVERY_AREA\DBA\CONT
                                                 ROLFILE\O1_MF_NGSTRSCT_.CTL
control_management_pack_access       string      DIAGNOSTIC+TUNING
core_dump_dest                       string      C:\Oracle\app\rabraghib\diag\r
                                                 dbms\dba\dba\cdump
cpu_count                            integer     16
cpu_min_count                        string      16
create_bitmap_area_size              integer     8388608
create_stored_outlines               string
cursor_bind_capture_destination      string      memory+disk
cursor_invalidation                  string      IMMEDIATE
cursor_sharing                       string      EXACT
cursor_space_for_time                boolean     FALSE
data_guard_max_io_time               integer     240
data_guard_max_longio_time           integer     240
data_guard_sync_latency              integer     0
data_transfer_cache_size             big integer 0
db_16k_cache_size                    big integer 0
db_2k_cache_size                     big integer 0
db_32k_cache_size                    big integer 0
db_4k_cache_size                     big integer 0
db_8k_cache_size                     big integer 0
db_big_table_cache_percent_target    string      0
db_block_buffers                     integer     0
db_block_checking                    string      FALSE
db_block_checksum                    string      TYPICAL
db_block_size                        integer     8192
db_cache_advice                      string      ON
db_cache_size                        big integer 0
db_create_file_dest                  string      C:\Oracle\app\rabraghib\oradat
                                                 a
db_create_online_log_dest_1          string
db_create_online_log_dest_2          string
db_create_online_log_dest_3          string
db_create_online_log_dest_4          string
db_create_online_log_dest_5          string
db_domain                            string

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
db_file_multiblock_read_count        integer     128
db_file_name_convert                 string
db_files                             integer     200
db_flash_cache_file                  string
db_flash_cache_size                  big integer 0
db_flashback_retention_target        integer     1440
db_index_compression_inheritance     string      NONE
db_keep_cache_size                   big integer 0
db_lost_write_protect                string      NONE
db_name                              string      DBA
db_performance_profile               string
db_recovery_file_dest                string      C:\Oracle\app\rabraghib\fast_r
                                                 ecovery_area
db_recovery_file_dest_size           big integer 8256M
db_recycle_cache_size                big integer 0
db_securefile                        string      PREFERRED
db_ultra_safe                        string      OFF
db_unique_name                       string      DBA
db_unrecoverable_scn_tracking        boolean     TRUE
db_writer_processes                  integer     2
dbwr_io_slaves                       integer     0
ddl_lock_timeout                     integer     0
default_sharing                      string      metadata
deferred_segment_creation            boolean     TRUE
dg_broker_config_file1               string      C:\ORACLE\PRODUCT\19C\DBHOME_1
                                                 \DATABASE\DR1DBA.DAT
dg_broker_config_file2               string      C:\ORACLE\PRODUCT\19C\DBHOME_1
                                                 \DATABASE\DR2DBA.DAT
dg_broker_start                      boolean     FALSE
diagnostic_dest                      string      C:\ORACLE\APP\RABRAGHIB
disable_pdb_feature                  big integer 0
disk_asynch_io                       boolean     TRUE
dispatchers                          string      (PROTOCOL=TCP) (SERVICE=DBAXDB
                                                 )
distributed_lock_timeout             integer     60
dml_locks                            integer     8588
dnfs_batch_size                      integer     4096
dst_upgrade_insert_conv              boolean     TRUE
enable_automatic_maintenance_pdb     boolean     TRUE
enable_ddl_logging                   boolean     FALSE
enable_dnfs_dispatcher               boolean     FALSE
enable_goldengate_replication        boolean     FALSE
enable_imc_with_mira                 boolean     FALSE
enable_pluggable_database            boolean     FALSE
enabled_PDBs_on_standby              string      *
encrypt_new_tablespaces              string      CLOUD_ONLY
event                                string
external_keystore_credential_locatio string
n
fal_client                           string
fal_server                           string
fast_start_io_target                 integer     0
fast_start_mttr_target               integer     0
fast_start_parallel_rollback         string      LOW
file_mapping                         boolean     FALSE
fileio_network_adapters              string
filesystemio_options                 string
fixed_date                           string
forward_listener                     string
gcs_server_processes                 integer     0
global_names                         boolean     FALSE
global_txn_processes                 integer     1
hash_area_size                       integer     131072
heat_map                             string      OFF
hi_shared_memory_address             integer     0
hs_autoregister                      boolean     TRUE
http_proxy                           string
ifile                                file
inmemory_adg_enabled                 boolean     TRUE
inmemory_automatic_level             string      OFF
inmemory_clause_default              string
inmemory_expressions_usage           string      ENABLE
inmemory_force                       string      DEFAULT
inmemory_max_populate_servers        integer     0
inmemory_optimized_arithmetic        string      DISABLE
inmemory_prefer_xmem_memcompress     string
inmemory_prefer_xmem_priority        string
inmemory_query                       string      ENABLE
inmemory_size                        big integer 0
inmemory_trickle_repopulate_servers_ integer     1
percent
inmemory_virtual_columns             string      MANUAL
inmemory_xmem_size                   big integer 0
instance_abort_delay_time            integer     0
instance_groups                      string
instance_mode                        string      READ-WRITE
instance_name                        string      dba
instance_number                      integer     0
instance_type                        string      RDBMS
instant_restore                      boolean     FALSE
java_jit_enabled                     boolean     TRUE
java_max_sessionspace_size           integer     0
java_pool_size                       big integer 0
java_restrict                        string      none
java_soft_sessionspace_limit         integer     0
job_queue_processes                  integer     320
large_pool_size                      big integer 0

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
ldap_directory_access                string      NONE
ldap_directory_sysauth               string      no
license_max_sessions                 integer     0
license_max_users                    integer     0
license_sessions_warning             integer     0
listener_networks                    string
lob_signature_enable                 boolean     FALSE
local_listener                       string      LISTENER_DBA
lock_name_space                      string
lock_sga                             boolean     FALSE
log_archive_config                   string
log_archive_dest                     string
log_archive_dest_1                   string
log_archive_dest_10                  string
log_archive_dest_11                  string
log_archive_dest_12                  string
log_archive_dest_13                  string
log_archive_dest_14                  string
log_archive_dest_15                  string
log_archive_dest_16                  string
log_archive_dest_17                  string
log_archive_dest_18                  string
log_archive_dest_19                  string
log_archive_dest_2                   string
log_archive_dest_20                  string
log_archive_dest_21                  string
log_archive_dest_22                  string
log_archive_dest_23                  string
log_archive_dest_24                  string
log_archive_dest_25                  string
log_archive_dest_26                  string
log_archive_dest_27                  string
log_archive_dest_28                  string
log_archive_dest_29                  string
log_archive_dest_3                   string
log_archive_dest_30                  string
log_archive_dest_31                  string
log_archive_dest_4                   string
log_archive_dest_5                   string
log_archive_dest_6                   string
log_archive_dest_7                   string
log_archive_dest_8                   string
log_archive_dest_9                   string
log_archive_dest_state_1             string      enable
log_archive_dest_state_10            string      enable
log_archive_dest_state_11            string      enable
log_archive_dest_state_12            string      enable
log_archive_dest_state_13            string      enable
log_archive_dest_state_14            string      enable
log_archive_dest_state_15            string      enable
log_archive_dest_state_16            string      enable
log_archive_dest_state_17            string      enable
log_archive_dest_state_18            string      enable
log_archive_dest_state_19            string      enable
log_archive_dest_state_2             string      enable
log_archive_dest_state_20            string      enable
log_archive_dest_state_21            string      enable
log_archive_dest_state_22            string      enable
log_archive_dest_state_23            string      enable
log_archive_dest_state_24            string      enable
log_archive_dest_state_25            string      enable
log_archive_dest_state_26            string      enable
log_archive_dest_state_27            string      enable
log_archive_dest_state_28            string      enable
log_archive_dest_state_29            string      enable
log_archive_dest_state_3             string      enable
log_archive_dest_state_30            string      enable
log_archive_dest_state_31            string      enable
log_archive_dest_state_4             string      enable
log_archive_dest_state_5             string      enable
log_archive_dest_state_6             string      enable
log_archive_dest_state_7             string      enable
log_archive_dest_state_8             string      enable
log_archive_dest_state_9             string      enable
log_archive_duplex_dest              string
log_archive_format                   string      ARC%S_%R.%T
log_archive_max_processes            integer     4
log_archive_min_succeed_dest         integer     1
log_archive_start                    boolean     FALSE
log_archive_trace                    integer     0
log_buffer                           big integer 19760K
log_checkpoint_interval              integer     0
log_checkpoint_timeout               integer     1800
log_checkpoints_to_alert             boolean     FALSE
log_file_name_convert                string
long_module_action                   boolean     TRUE
max_datapump_jobs_per_pdb            string      100
max_datapump_parallel_per_job        string      50
max_dispatchers                      integer
max_dump_file_size                   string      unlimited
max_idle_blocker_time                integer     0
max_idle_time                        integer     0
max_iops                             integer     0
max_mbps                             integer     0
max_pdbs                             integer     254
max_shared_servers                   integer
max_string_size                      string      STANDARD

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
memoptimize_pool_size                big integer 0
memory_max_target                    big integer 0
memory_target                        big integer 0
multishard_query_data_consistency    string      strong
multishard_query_partial_results     string      not allowed
nls_calendar                         string      GREGORIAN
nls_comp                             string      BINARY
nls_currency                         string      $
nls_date_format                      string      DD-MON-RR
nls_date_language                    string      AMERICAN
nls_dual_currency                    string      $
nls_iso_currency                     string      AMERICA
nls_language                         string      AMERICAN
nls_length_semantics                 string      BYTE
nls_nchar_conv_excp                  string      FALSE
nls_numeric_characters               string      .,
nls_sort                             string      BINARY
nls_territory                        string      AMERICA
nls_time_format                      string      HH.MI.SSXFF AM
nls_time_tz_format                   string      HH.MI.SSXFF AM TZR
nls_timestamp_format                 string      DD-MON-RR HH.MI.SSXFF AM
nls_timestamp_tz_format              string      DD-MON-RR HH.MI.SSXFF AM TZR
noncdb_compatible                    boolean     FALSE
object_cache_max_size_percent        integer     10
object_cache_optimal_size            integer     10240000
ofs_threads                          integer     4
olap_page_pool_size                  big integer 0
one_step_plugin_for_pdb_with_tde     boolean     FALSE
open_cursors                         integer     300
open_links                           integer     4
open_links_per_instance              integer     4
optimizer_adaptive_plans             boolean     TRUE
optimizer_adaptive_reporting_only    boolean     FALSE
optimizer_adaptive_statistics        boolean     FALSE
optimizer_capture_sql_plan_baselines boolean     FALSE
optimizer_dynamic_sampling           integer     2
optimizer_features_enable            string      19.1.0
optimizer_ignore_hints               boolean     FALSE
optimizer_ignore_parallel_hints      boolean     FALSE
optimizer_index_caching              integer     0
optimizer_index_cost_adj             integer     100
optimizer_inmemory_aware             boolean     TRUE
optimizer_mode                       string      ALL_ROWS
optimizer_secure_view_merging        boolean     TRUE
optimizer_use_invisible_indexes      boolean     FALSE
optimizer_use_pending_statistics     boolean     FALSE
optimizer_use_sql_plan_baselines     boolean     TRUE
os_authent_prefix                    string      OPS$
os_roles                             boolean     FALSE
outbound_dblink_protocols            string      ALL
parallel_adaptive_multi_user         boolean     FALSE
parallel_degree_limit                string      CPU
parallel_degree_policy               string      MANUAL
parallel_execution_message_size      integer     16384
parallel_force_local                 boolean     FALSE
parallel_instance_group              string
parallel_max_servers                 integer     320
parallel_min_degree                  string      1
parallel_min_percent                 integer     0
parallel_min_servers                 integer     32
parallel_min_time_threshold          string      AUTO
parallel_servers_target              integer     128
parallel_threads_per_cpu             integer     1
pdb_file_name_convert                string
pdb_lockdown                         string
pdb_os_credential                    string
pdb_template                         string
permit_92_wrap_format                boolean     TRUE
pga_aggregate_limit                  big integer 5684M
pga_aggregate_target                 big integer 2842M
plscope_settings                     string      IDENTIFIERS:NONE
plsql_ccflags                        string
plsql_code_type                      string      INTERPRETED
plsql_debug                          boolean     FALSE
plsql_optimize_level                 integer     2
plsql_v2_compatibility               boolean     FALSE
plsql_warnings                       string      DISABLE:ALL
pre_page_sga                         boolean     TRUE
private_temp_table_prefix            string      ORA$PTT_
processes                            integer     1280
processor_group_name                 string
query_rewrite_enabled                string      TRUE
query_rewrite_integrity              string      enforced
rdbms_server_dn                      string
read_only_open_delayed               boolean     FALSE
recovery_parallelism                 integer     0
recyclebin                           string      on
redo_transport_user                  string
remote_dependencies_mode             string      TIMESTAMP
remote_listener                      string
remote_login_passwordfile            string      EXCLUSIVE
remote_os_authent                    boolean     FALSE
remote_os_roles                      boolean     FALSE
remote_recovery_file_dest            string
replication_dependency_tracking      boolean     TRUE
resource_limit                       boolean     FALSE
resource_manage_goldengate           boolean     FALSE

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
resource_manager_cpu_allocation      integer     16
resource_manager_plan                string
result_cache_max_result              integer     5
result_cache_max_size                big integer 43776K
result_cache_mode                    string      MANUAL
result_cache_remote_expiration       integer     0
resumable_timeout                    integer     0
rollback_segments                    string
scheduler_follow_pdbtz               boolean     FALSE
sec_case_sensitive_logon             boolean     TRUE
sec_max_failed_login_attempts        integer     3
sec_protocol_error_further_action    string      (DROP,3)
sec_protocol_error_trace_action      string      TRACE
sec_return_server_release_banner     boolean     FALSE
serial_reuse                         string      disable
service_names                        string      DBA
session_cached_cursors               integer     50
session_max_open_files               integer     10
sessions                             integer     1952
sga_max_size                         big integer 8544M
sga_min_size                         big integer 0
sga_target                           big integer 8544M
shadow_core_dump                     string      none
shared_memory_address                integer     0
shared_pool_reserved_size            big integer 68786585
shared_pool_size                     big integer 0
shared_server_sessions               integer
shared_servers                       integer     1
shrd_dupl_table_refresh_rate         integer     60
skip_unusable_indexes                boolean     TRUE
smtp_out_server                      string
sort_area_retained_size              integer     0
sort_area_size                       integer     65536
spatial_vector_acceleration          boolean     FALSE
spfile                               string      C:\ORACLE\PRODUCT\19C\DBHOME_1
                                                 \DATABASE\SPFILEDBA.ORA
sql92_security                       boolean     TRUE
sql_trace                            boolean     FALSE
sqltune_category                     string      DEFAULT
ssl_wallet                           string
standby_db_preserve_states           string      NONE
standby_file_management              string      MANUAL
standby_pdb_source_file_dblink       string
standby_pdb_source_file_directory    string
star_transformation_enabled          string      FALSE
statistics_level                     string      TYPICAL
streams_pool_size                    big integer 0
tape_asynch_io                       boolean     TRUE
target_pdbs                          integer     0
tde_configuration                    string
temp_undo_enabled                    boolean     FALSE
thread                               integer     0
threaded_execution                   boolean     FALSE
timed_os_statistics                  integer     0
timed_statistics                     boolean     TRUE
trace_enabled                        boolean     TRUE
tracefile_identifier                 string
transactions                         integer     2147
transactions_per_rollback_segment    integer     5
undo_management                      string      AUTO
undo_retention                       integer     900
undo_tablespace                      string      UNDOTBS1
unified_audit_sga_queue_size         integer     1048576
unified_audit_systemlog              boolean     FALSE
uniform_log_timestamp_format         boolean     TRUE
use_dedicated_broker                 boolean     FALSE
use_large_pages                      string      TRUE
user_dump_dest                       string      C:\ORACLE\PRODUCT\19C\DBHOME_1
                                                 \RDBMS\TRACE
wallet_root                          string
workarea_size_policy                 string      AUTO
xml_db_events                        string      enable
```

```sh
SQL> SELECT * FROM V$PARAMETER;

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
        52 lock_name_space                                                                           2


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE lock name space used for generating lock names for standby/clone database
                                                                                                                                                                                                                                                                1022980314          0

        53 processes                                                                                 3
1280
1280
0                                                                                                                                                                                                                                                               FALSE     FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE TRUE  user processes
                                                                                                                                                                                                                                                                4162014761          0

        54 sessions                                                                                  3
1952
1952
                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  user and system sessions
                                                                                                                                                                                                                                                                3194028855          0

        71 timed_statistics                                                                          1
TRUE
TRUE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maintain internal timing statistics
                                                                                                                                                                                                                                                                2224114877          0

        72 timed_os_statistics                                                                       3
0
0
0                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE internal os statistic gathering interval in seconds
                                                                                                                                                                                                                                                                2425331770          0

        73 resource_limit                                                                            1
FALSE
FALSE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
SYSTEM_MOD FALSE FALSE FALSE master switch for resource limit
                                                                                                                                                                                                                                                                  19363908          0

        74 license_max_sessions                                                                      3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE maximum number of non-system user sessions allowed
                                                                                                                                                                                                                                                                2409810571          0

        75 license_sessions_warning                                                                  3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE warning level for number of non-system user sessions
                                                                                                                                                                                                                                                                4168462818          0

        84 long_module_action                                                                        1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Use longer module and action
                                                                                                                                                                                                                                                                3000737841          0

       106 standby_db_preserve_states                                                                2
NONE
NONE
NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Preserve state cross standby role transition
                                                                                                                                                                                                                                                                1862199831          0

       110 instance_abort_delay_time                                                                 3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE time to delay an internal initiated abort (in seconds)
                                                                                                                                                                                                                                                                2964226596          0

       125 cpu_count                                                                                 3
16
16
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maximum number of CPUs
                                                                                                                                                                                                                                                                1095434542          0

       126 cpu_min_count                                                                             2
16
16

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE minimum number of CPUs required
                                                                                                                                                                                                                                                                4228462918          0

       136 instance_groups                                                                           2


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE list of instance group names
                                                                                                                                                                                                                                                                 714080904          0

       145 event                                                                                     2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE debug event control - default null string
                                                                                                                                                                                                                                                                 557769962          0

       160 sga_max_size                                                                              6
8959033344
8544M
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE max total SGA size
internally adjusted                                                                                                                                                                                                                                             3640569645          0

       167 use_large_pages                                                                           2
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Use large pages if available (TRUE/FALSE/ONLY)
                                                                                                                                                                                                                                                                3303635063          0

       176 pre_page_sga                                                                              1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE pre-page sga for process
                                                                                                                                                                                                                                                                4157293338          0

       177 shared_memory_address                                                                     3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE SGA starting address (low order 32-bits on 64-bit platforms)
                                                                                                                                                                                                                                                                1147088340          0

       178 hi_shared_memory_address                                                                  3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE SGA starting address (high order 32-bits on 64-bit platforms)
                                                                                                                                                                                                                                                                2467282562          0

       180 lock_sga                                                                                  1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Lock entire SGA in physical memory
                                                                                                                                                                                                                                                                3105560606          0

       234 processor_group_name                                                                      2


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Name of the processor group that this instance should run in.
                                                                                                                                                                                                                                                                3670365524          0

       264 allow_group_access_to_sga                                                                 1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Allow read access for SGA to users of Oracle owner group
                                                                                                                                                                                                                                                                1282645390          0

       274 sga_min_size                                                                              6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Minimum, guaranteed size of PDB's SGA
                                                                                                                                                                                                                                                                1499658341          0

       277 shared_pool_size                                                                          6
0
0
134217728                                                                                                                                                                                                                                                       TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE size in bytes of shared pool
                                                                                                                                                                                                                                                                1378805370          0

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------

       279 large_pool_size                                                                           6
0
0
134217728                                                                                                                                                                                                                                                       TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE size in bytes of large pool
                                                                                                                                                                                                                                                                4033299612          0

       281 java_pool_size                                                                            6
0
0
25165824                                                                                                                                                                                                                                                        TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE size in bytes of java pool
                                                                                                                                                                                                                                                                 682389752          0

       283 streams_pool_size                                                                         6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE size in bytes of the streams pool
                                                                                                                                                                                                                                                                4113905875          0

       287 shared_pool_reserved_size                                                                 6
68786585
68786585
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE size in bytes of reserved area of shared pool
                                                                                                                                                                                                                                                                3099794371          0

       290 java_soft_sessionspace_limit                                                              3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE warning limit on size in bytes of a Java sessionspace
                                                                                                                                                                                                                                                                2289238341          0

       291 java_max_sessionspace_size                                                                3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE max allowed size in bytes of a Java sessionspace
                                                                                                                                                                                                                                                                2976582011          0

       293 pga_aggregate_limit                                                                       6
5960105984
5684M
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE limit of aggregate PGA memory for the instance or PDB
                                                                                                                                                                                                                                                                 473987584          0

       316 spfile                                                                                    2
C:\ORACLE\PRODUCT\19C\DBHOME_1\DATABASE\SPFILEDBA.ORA
C:\ORACLE\PRODUCT\19C\DBHOME_1\DATABASE\SPFILEDBA.ORA
NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE server parameter file
                                                                                                                                                                                                                                                                3653611964          0

       317 instance_type                                                                             2
RDBMS
RDBMS
RDBMS                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE type of instance to be executed
                                                                                                                                                                                                                                                                3061809694          0

       331 uniform_log_timestamp_format                                                              1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE use uniform timestamp formats vs pre-12.2 formats
                                                                                                                                                                                                                                                                4010398416          0

       368 nls_language                                                                              2
AMERICAN
AMERICAN
AMERICAN                                                                                                                                                                                                                                                        FALSE     TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE TRUE  NLS language name
                                                                                                                                                                                                                                                                3485237129          0

       369 nls_territory                                                                             2
AMERICA
AMERICA
AMERICA                                                                                                                                                                                                                                                         FALSE     TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE TRUE  NLS territory name
                                                                                                                                                                                                                                                                4101776966          0

       370 nls_sort                                                                                  2
BINARY

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
BINARY
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE NLS linguistic definition name
                                                                                                                                                                                                                                                                1540560305          0

       371 nls_date_language                                                                         2
AMERICAN
AMERICAN
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE NLS date language name
                                                                                                                                                                                                                                                                1568340031          0

       372 nls_date_format                                                                           2
DD-MON-RR
DD-MON-RR
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE NLS Oracle date format
                                                                                                                                                                                                                                                                 677968994          0

       373 nls_currency                                                                              2
$
$
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE NLS local currency symbol
                                                                                                                                                                                                                                                                1866631167          0

       374 nls_numeric_characters                                                                    2
.,
.,
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE NLS numeric characters
                                                                                                                                                                                                                                                                1350504691          0

       375 nls_iso_currency                                                                          2
AMERICA
AMERICA
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE NLS ISO currency territory name
                                                                                                                                                                                                                                                                1902084911          0

       376 nls_calendar                                                                              2
GREGORIAN
GREGORIAN
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE NLS calendar system name
                                                                                                                                                                                                                                                                 600406646          0

       377 nls_time_format                                                                           2
HH.MI.SSXFF AM
HH.MI.SSXFF AM
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE time format
                                                                                                                                                                                                                                                                 279591871          0

       378 nls_timestamp_format                                                                      2
DD-MON-RR HH.MI.SSXFF AM
DD-MON-RR HH.MI.SSXFF AM
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE time stamp format
                                                                                                                                                                                                                                                                1867855122          0

       379 nls_time_tz_format                                                                        2
HH.MI.SSXFF AM TZR
HH.MI.SSXFF AM TZR
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE time with timezone format
                                                                                                                                                                                                                                                                3395216182          0

       380 nls_timestamp_tz_format                                                                   2
DD-MON-RR HH.MI.SSXFF AM TZR
DD-MON-RR HH.MI.SSXFF AM TZR
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE timestamp with timezone format
                                                                                                                                                                                                                                                                 197674624          0

       381 nls_dual_currency                                                                         2
$
$
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE Dual currency symbol
                                                                                                                                                                                                                                                                3671532261          0

       382 nls_comp                                                                                  2
BINARY
BINARY
BINARY                                                                                                                                                                                                                                                          TRUE      TRUE  FALSE     TRUE  FALSE
MODIFIED   FALSE FALSE FALSE NLS comparison

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
                                                                                                                                                                                                                                                                2564149862          0

       383 nls_length_semantics                                                                      2
BYTE
BYTE
BYTE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE create columns using byte or char semantics by default
                                                                                                                                                                                                                                                                 726541850          0

       384 nls_nchar_conv_excp                                                                       2
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE NLS raise an exception instead of allowing implicit conversion
                                                                                                                                                                                                                                                                 928612038          0

       389 disk_asynch_io                                                                            1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Use asynch I/O for random access devices
                                                                                                                                                                                                                                                                 629465343          0

       390 tape_asynch_io                                                                            1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Use asynch I/O requests for tape devices
                                                                                                                                                                                                                                                                4219463829          0

       392 dbwr_io_slaves                                                                            3
0
0
                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE DBWR I/O slaves
                                                                                                                                                                                                                                                                3394903742          0

       396 backup_tape_io_slaves                                                                     1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE DEFERRED  FALSE TRUE
FALSE      FALSE FALSE FALSE BACKUP Tape I/O slaves
                                                                                                                                                                                                                                                                3484415485          0

       404 fileio_network_adapters                                                                   2


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Network Adapters for File I/O
                                                                                                                                                                                                                                                                3529525450          0

       406 filesystemio_options                                                                      2


asynch                                                                                                                                                                                                                                                          TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE IO operations on filesystem files
                                                                                                                                                                                                                                                                 752770605          0

       407 dnfs_batch_size                                                                           3
4096
4096
4096                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Max number of dNFS asynch I/O requests queued per session
                                                                                                                                                                                                                                                                1994133209          0

       422 clonedb                                                                                   1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE clone database
                                                                                                                                                                                                                                                                 928499171          0

       423 instant_restore                                                                           1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE instant repopulation of datafiles
                                                                                                                                                                                                                                                                4142333245          0

       433 http_proxy                                                                                2


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE http_proxy
                                                                                                                                                                                                                                                                3663661791          0

       434 ssl_wallet                                                                                2

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE ssl_wallet
                                                                                                                                                                                                                                                                2995267759          0

       439 ofs_threads                                                                               3
4
4
4                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Number of OFS threads
                                                                                                                                                                                                                                                                1131849260          0

       452 resource_manager_cpu_allocation                                                           3
16
16
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE TRUE  FALSE Resource Manager CPU allocation
                                                                                                                                                                                                                                                                2295969896          0

       454 resource_manager_plan                                                                     2


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE resource mgr top plan
                                                                                                                                                                                                                                                                 771115908          0

       472 db_performance_profile                                                                    2


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Database performance category
                                                                                                                                                                                                                                                                3630520311          0

       476 max_iops                                                                                  3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE MAX IO per second
                                                                                                                                                                                                                                                                 533109382          0

       477 max_mbps                                                                                  3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE MAX MB per second
                                                                                                                                                                                                                                                                3697729492          0

       480 max_idle_time                                                                             3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maximum session idle time in minutes
                                                                                                                                                                                                                                                                1802489217          0

       481 max_idle_blocker_time                                                                     3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maximum idle time for a blocking session in minutes
                                                                                                                                                                                                                                                                 290450916          0

       763 cluster_interconnects                                                                     2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE interconnects for RAC use
                                                                                                                                                                                                                                                                 453198651          0

       836 file_mapping                                                                              1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE enable file mapping
                                                                                                                                                                                                                                                                 232153461          0

       844 max_datapump_jobs_per_pdb                                                                 2
100
100
100                                                                                                                                                                                                                                                             TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maximum number of concurrent Data Pump Jobs per PDB
                                                                                                                                                                                                                                                                2176709606          0

       845 max_datapump_parallel_per_job                                                             2
50
50
50                                                                                                                                                                                                                                                              TRUE      FALSE IMMEDIATE TRUE  TRUE

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
FALSE      FALSE FALSE FALSE maximum number of parallel processes per Data Pump Job
                                                                                                                                                                                                                                                                1889722817          0

       847 service_names                                                                             2
DBA
DBA
                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE service names supported by the instance
                                                                                                                                                                                                                                                                 715667293          0

       866 threaded_execution                                                                        1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Threaded Execution Mode
                                                                                                                                                                                                                                                                 606669933          0

       952 clonedb_dir                                                                               2


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE CloneDB Directory
                                                                                                                                                                                                                                                                 924431809          0

       963 enable_dnfs_dispatcher                                                                    1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Enable DNFS Dispatcher
                                                                                                                                                                                                                                                                1212402461          0

      1074 gcs_server_processes                                                                      3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE number of background gcs server processes to start
                                                                                                                                                                                                                                                                3586934196          0

      1091 active_instance_count                                                                     3


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE number of active instances in the cluster database
                                                                                                                                                                                                                                                                1385697455          0

      1238 instance_mode                                                                             2
READ-WRITE
READ-WRITE
read-write                                                                                                                                                                                                                                                      TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE indicates whether the instance read-only or read-write or read-mostly
                                                                                                                                                                                                                                                                2136961442          0

      1558 sga_target                                                                                6
8959033344
8544M
0                                                                                                                                                                                                                                                               FALSE     FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  Target size of SGA
                                                                                                                                                                                                                                                                3134551790          0

      1560 memory_target                                                                             6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Target size of Oracle SGA and PGA memory
                                                                                                                                                                                                                                                                1127054141          0

      1561 memory_max_target                                                                         6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Max size for Memory Target
                                                                                                                                                                                                                                                                3306918234          0

      1595 control_files                                                                             2
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\CONTROLFILE\O1_MF_NGSTRSCM_.CTL, C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\CONTROLFILE\O1_MF_NGSTRSCT_.CTL
C:\ORACLE\APP\RABRAGHIB\ORADATA\DBA\CONTROLFILE\O1_MF_NGSTRSCM_.CTL, C:\ORACLE\APP\RABRAGHIB\FAST_RECOVERY_AREA\DBA\CONTROLFILE\O1_MF_NGSTRSCT_.CTL
?=\DATABASE\CTL1%ORACLE_SID%.ORA                                                                                                                                                                                                                                FALSE     FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE TRUE  control file names list
                                                                                                                                                                                                                                                                2567365799          0

      1604 db_file_name_convert                                                                      2


                                                                                                                                                                                                                                                                TRUE      TRUE  FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE datafile name convert patterns and strings for standby/clone db
                                                                                                                                                                                                                                                                2967069573          0


       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
      1605 log_file_name_convert                                                                     2


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE logfile name convert patterns and strings for standby/clone db
                                                                                                                                                                                                                                                                3861982543          0

      1606 control_file_record_keep_time                                                             3
7
7
7                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE control file record keep time in days
                                                                                                                                                                                                                                                                  98688804          0

      1613 db_block_buffers                                                                          3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE Number of database blocks cached in memory
                                                                                                                                                                                                                                                                2234540729          0

      1617 db_block_checksum                                                                         2
TYPICAL
TYPICAL
TYPICAL                                                                                                                                                                                                                                                         TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE store checksum in db blocks and check during reads
                                                                                                                                                                                                                                                                 236379301          0

      1618 db_ultra_safe                                                                             2
OFF
OFF
OFF                                                                                                                                                                                                                                                             TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Sets defaults for other parameters that control protection levels
                                                                                                                                                                                                                                                                  93442106          0

      1619 db_block_size                                                                             3
8192
8192
8192                                                                                                                                                                                                                                                            FALSE     FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE TRUE  Size of database block in bytes
                                                                                                                                                                                                                                                                3433134853          0

      1634 db_cache_size                                                                             6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Size of DEFAULT buffer pool for standard block size buffers
                                                                                                                                                                                                                                                                1878231416          0

      1636 db_2k_cache_size                                                                          6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Size of cache for 2K buffers
                                                                                                                                                                                                                                                                1251260559          0

      1637 db_4k_cache_size                                                                          6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Size of cache for 4K buffers
                                                                                                                                                                                                                                                                2460170291          0

      1638 db_8k_cache_size                                                                          6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Size of cache for 8K buffers
                                                                                                                                                                                                                                                                1564706367          0

      1639 db_16k_cache_size                                                                         6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Size of cache for 16K buffers
                                                                                                                                                                                                                                                                1652300362          0

      1640 db_32k_cache_size                                                                         6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Size of cache for 32K buffers
                                                                                                                                                                                                                                                                  63005144          0

      1641 db_keep_cache_size                                                                        6
0
0

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Size of KEEP buffer pool for standard block size buffers
                                                                                                                                                                                                                                                                1851163622          0

      1642 db_recycle_cache_size                                                                     6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Size of RECYCLE buffer pool for standard block size buffers
                                                                                                                                                                                                                                                                 409865660          0

      1643 memoptimize_pool_size                                                                     6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Size of cache for imoltp buffers
                                                                                                                                                                                                                                                                 822772958          0

      1648 db_big_table_cache_percent_target                                                         2
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Big table cache target size in percentage
                                                                                                                                                                                                                                                                2539063750          0

      1668 encrypt_new_tablespaces                                                                   2
CLOUD_ONLY
CLOUD_ONLY
CLOUD_ONLY                                                                                                                                                                                                                                                      TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE whether to encrypt newly created tablespaces
                                                                                                                                                                                                                                                                2650595996          0

      1678 db_writer_processes                                                                       3
2
2
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE number of background database writer  processes to start
                                                                                                                                                                                                                                                                2675391963          0

      1707 buffer_pool_keep                                                                          2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE Number of database blocks/latches in keep buffer pool
                                                                                                                                                                                                                                                                4221146327          0

      1708 buffer_pool_recycle                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE Number of database blocks/latches in recycle buffer pool
                                                                                                                                                                                                                                                                 243965399          0

      1771 db_flash_cache_file                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE flash cache file for default block size
                                                                                                                                                                                                                                                                2154593857          0

      1772 db_flash_cache_size                                                                       6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE flash cache size for db_flash_cache_file
                                                                                                                                                                                                                                                                2662488753          0

      1825 db_cache_advice                                                                           2
ON
ON
OFF                                                                                                                                                                                                                                                             TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Buffer cache sizing advisory
                                                                                                                                                                                                                                                                  76537751          0

      1845 compatible                                                                                2
19.0.0
19.0.0
                                                                                                                                                                                                                                                                FALSE     FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE TRUE  Database will be completely compatible with this software version
                                                                                                                                                                                                                                                                2586206788          0

      1865 log_archive_dest_1                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE TRUE  archival destination #1 text string
                                                                                                                                                                                                                                                                2668113655          0

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------

      1866 log_archive_dest_2                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE TRUE  archival destination #2 text string
                                                                                                                                                                                                                                                                 993174268          0

      1867 log_archive_dest_3                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #3 text string
                                                                                                                                                                                                                                                                4019416444          0

      1868 log_archive_dest_4                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #4 text string
                                                                                                                                                                                                                                                                4076933173          0

      1869 log_archive_dest_5                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #5 text string
                                                                                                                                                                                                                                                                2983371913          0

      1870 log_archive_dest_6                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #6 text string
                                                                                                                                                                                                                                                                3163254911          0

      1871 log_archive_dest_7                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #7 text string
                                                                                                                                                                                                                                                                1195731386          0

      1872 log_archive_dest_8                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #8 text string
                                                                                                                                                                                                                                                                1294131998          0

      1873 log_archive_dest_9                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #9 text string
                                                                                                                                                                                                                                                                2975895765          0

      1874 log_archive_dest_10                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #10 text string
                                                                                                                                                                                                                                                                4052929217          0

      1875 log_archive_dest_11                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #11 text string
                                                                                                                                                                                                                                                                 250996408          0

      1876 log_archive_dest_12                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #12 text string
                                                                                                                                                                                                                                                                2055242793          0

      1877 log_archive_dest_13                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #13 text string
                                                                                                                                                                                                                                                                3129541886          0

      1878 log_archive_dest_14                                                                       2


       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------

NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #14 text string
                                                                                                                                                                                                                                                                 646973396          0

      1879 log_archive_dest_15                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #15 text string
                                                                                                                                                                                                                                                                2102065363          0

      1880 log_archive_dest_16                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #16 text string
                                                                                                                                                                                                                                                                3433075299          0

      1881 log_archive_dest_17                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #17 text string
                                                                                                                                                                                                                                                                3605958982          0

      1882 log_archive_dest_18                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #18 text string
                                                                                                                                                                                                                                                                2185923656          0

      1883 log_archive_dest_19                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #19 text string
                                                                                                                                                                                                                                                                3460444459          0

      1884 log_archive_dest_20                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #20 text string
                                                                                                                                                                                                                                                                4223402204          0

      1885 log_archive_dest_21                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #21 text string
                                                                                                                                                                                                                                                                1524973738          0

      1886 log_archive_dest_22                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #22 text string
                                                                                                                                                                                                                                                                2302788208          0

      1887 log_archive_dest_23                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #23 text string
                                                                                                                                                                                                                                                                 428356674          0

      1888 log_archive_dest_24                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #24 text string
                                                                                                                                                                                                                                                                 875888895          0

      1889 log_archive_dest_25                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #25 text string
                                                                                                                                                                                                                                                                2545053957          0

      1890 log_archive_dest_26                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #26 text string

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
                                                                                                                                                                                                                                                                1817558786          0

      1891 log_archive_dest_27                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #27 text string
                                                                                                                                                                                                                                                                4097113290          0

      1892 log_archive_dest_28                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #28 text string
                                                                                                                                                                                                                                                                1607184325          0

      1893 log_archive_dest_29                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #29 text string
                                                                                                                                                                                                                                                                3817697632          0

      1894 log_archive_dest_30                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #30 text string
                                                                                                                                                                                                                                                                2615509879          0

      1895 log_archive_dest_31                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #31 text string
                                                                                                                                                                                                                                                                3017163142          0

      1896 log_archive_dest_state_1                                                                  2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE TRUE  archival destination #1 state text string
                                                                                                                                                                                                                                                                2730384854          0

      1897 log_archive_dest_state_2                                                                  2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE TRUE  archival destination #2 state text string
                                                                                                                                                                                                                                                                 148092523          0

      1898 log_archive_dest_state_3                                                                  2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #3 state text string
                                                                                                                                                                                                                                                                2513869874          0

      1899 log_archive_dest_state_4                                                                  2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #4 state text string
                                                                                                                                                                                                                                                                3691366817          0

      1900 log_archive_dest_state_5                                                                  2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #5 state text string
                                                                                                                                                                                                                                                                3081952655          0

      1901 log_archive_dest_state_6                                                                  2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #6 state text string
                                                                                                                                                                                                                                                                 304021296          0

      1902 log_archive_dest_state_7                                                                  2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #7 state text string
                                                                                                                                                                                                                                                                3630253584          0

      1903 log_archive_dest_state_8                                                                  2

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #8 state text string
                                                                                                                                                                                                                                                                3554679994          0

      1904 log_archive_dest_state_9                                                                  2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #9 state text string
                                                                                                                                                                                                                                                                1436305019          0

      1905 log_archive_dest_state_10                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #10 state text string
                                                                                                                                                                                                                                                                1751244906          0

      1906 log_archive_dest_state_11                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #11 state text string
                                                                                                                                                                                                                                                                2886606469          0

      1907 log_archive_dest_state_12                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #12 state text string
                                                                                                                                                                                                                                                                3304517691          0

      1908 log_archive_dest_state_13                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #13 state text string
                                                                                                                                                                                                                                                                2269052938          0

      1909 log_archive_dest_state_14                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #14 state text string
                                                                                                                                                                                                                                                                2727699920          0

      1910 log_archive_dest_state_15                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #15 state text string
                                                                                                                                                                                                                                                                2514322449          0

      1911 log_archive_dest_state_16                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #16 state text string
                                                                                                                                                                                                                                                                2187424721          0

      1912 log_archive_dest_state_17                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #17 state text string
                                                                                                                                                                                                                                                                1347081708          0

      1913 log_archive_dest_state_18                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #18 state text string
                                                                                                                                                                                                                                                                2558416988          0

      1914 log_archive_dest_state_19                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #19 state text string
                                                                                                                                                                                                                                                                1838072217          0

      1915 log_archive_dest_state_20                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
FALSE      FALSE FALSE FALSE archival destination #20 state text string
                                                                                                                                                                                                                                                                2897696991          0

      1916 log_archive_dest_state_21                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #21 state text string
                                                                                                                                                                                                                                                                1810950964          0

      1917 log_archive_dest_state_22                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #22 state text string
                                                                                                                                                                                                                                                                3965758431          0

      1918 log_archive_dest_state_23                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #23 state text string
                                                                                                                                                                                                                                                                1640771709          0

      1919 log_archive_dest_state_24                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #24 state text string
                                                                                                                                                                                                                                                                 312358666          0

      1920 log_archive_dest_state_25                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #25 state text string
                                                                                                                                                                                                                                                                2480335086          0

      1921 log_archive_dest_state_26                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #26 state text string
                                                                                                                                                                                                                                                                2373194801          0

      1922 log_archive_dest_state_27                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #27 state text string
                                                                                                                                                                                                                                                                3084460413          0

      1923 log_archive_dest_state_28                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #28 state text string
                                                                                                                                                                                                                                                                1760097473          0

      1924 log_archive_dest_state_29                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #29 state text string
                                                                                                                                                                                                                                                                2023610917          0

      1925 log_archive_dest_state_30                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #30 state text string
                                                                                                                                                                                                                                                                2972207749          0

      1926 log_archive_dest_state_31                                                                 2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination #31 state text string
                                                                                                                                                                                                                                                                4128759905          0

      1927 log_archive_start                                                                         1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE start archival process on SGA initialization
                                                                                                                                                                                                                                                                 952772995          0


       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
      1928 log_archive_dest                                                                          2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE archival destination text string
                                                                                                                                                                                                                                                                2428527576          0

      1929 log_archive_duplex_dest                                                                   2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE duplex archival destination text string
                                                                                                                                                                                                                                                                3687644184          0

      1930 log_archive_min_succeed_dest                                                              3
1
1
1                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE minimum number of archive destinations that must succeed
                                                                                                                                                                                                                                                                3835057806          0

      1935 fal_client                                                                                2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE FAL client
                                                                                                                                                                                                                                                                1512728298          0

      1936 fal_server                                                                                2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE FAL server list
                                                                                                                                                                                                                                                                  72419950          0

      1938 log_archive_trace                                                                         3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Establish archive operation tracing level
                                                                                                                                                                                                                                                                 967210318          0

      1948 data_guard_sync_latency                                                                   3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Data Guard SYNC latency
                                                                                                                                                                                                                                                                1162850028          0

      1955 log_archive_config                                                                        2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE log archive config
                                                                                                                                                                                                                                                                1745268181          0

      1959 log_archive_format                                                                        2
ARC%S_%R.%T
ARC%S_%R.%T
ARC%S_%R.%T                                                                                                                                                                                                                                                     TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE archival destination format
                                                                                                                                                                                                                                                                 267180648          0

      1960 data_guard_max_io_time                                                                    3
240
240
240                                                                                                                                                                                                                                                             TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE maximum I/O time before process considered hung
                                                                                                                                                                                                                                                                2540830474          0

      1961 data_guard_max_longio_time                                                                3
240
240
240                                                                                                                                                                                                                                                             TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE maximum long I/O time before process considered hung
                                                                                                                                                                                                                                                                3495862319          0

      1975 redo_transport_user                                                                       2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Data Guard transport user when using password file
                                                                                                                                                                                                                                                                2619943614          0

      1980 log_archive_max_processes                                                                 3
4
4

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
4                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE maximum number of active ARCH processes
                                                                                                                                                                                                                                                                3132953756          0

      1998 log_buffer                                                                                6
20234240
19760K
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE redo circular buffer size
log buffer update                                                                                                                                                                                                                                               1173026923          0

      2004 log_checkpoint_interval                                                                   3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE # redo blocks checkpoint threshold
                                                                                                                                                                                                                                                                 421865232          0

      2005 log_checkpoint_timeout                                                                    3
1800
1800
1800                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Maximum time interval between checkpoints in seconds
                                                                                                                                                                                                                                                                1325866608          0

      2007 archive_lag_target                                                                        3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Maximum number of seconds of redos the standby could lose
                                                                                                                                                                                                                                                                 592789495          0

      2069 db_files                                                                                  3
200
200
200                                                                                                                                                                                                                                                             TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE max allowable # db files
                                                                                                                                                                                                                                                                 314572703          0

      2070 db_file_multiblock_read_count                                                             3
128
128
0                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE db block to be read each IO
                                                                                                                                                                                                                                                                1428169303          0

      2074 read_only_open_delayed                                                                    1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE if TRUE delay opening of read only files until first access
                                                                                                                                                                                                                                                                3134028732          0

      2075 cluster_database                                                                          1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE TRUE  if TRUE startup in cluster database mode
                                                                                                                                                                                                                                                                3044213568          0

      2076 cluster_database_instances                                                                3
1
1
                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE number of instances to use for sizing cluster db SGA structures
                                                                                                                                                                                                                                                                2296134110          0

      2077 db_create_file_dest                                                                       2
C:\Oracle\app\rabraghib\oradata
C:\Oracle\app\rabraghib\oradata
NONE                                                                                                                                                                                                                                                            FALSE     TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  default database location
                                                                                                                                                                                                                                                                 203090614          0

      2078 db_create_online_log_dest_1                                                               2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  online log/controlfile destination #1
                                                                                                                                                                                                                                                                1631516011          0

      2079 db_create_online_log_dest_2                                                               2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  online log/controlfile destination #2
                                                                                                                                                                                                                                                                 563999388          0

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------

      2080 db_create_online_log_dest_3                                                               2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE online log/controlfile destination #3
                                                                                                                                                                                                                                                                1878635215          0

      2081 db_create_online_log_dest_4                                                               2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE online log/controlfile destination #4
                                                                                                                                                                                                                                                                2503927821          0

      2082 db_create_online_log_dest_5                                                               2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE online log/controlfile  destination #5
                                                                                                                                                                                                                                                                1433039549          0

      2083 db_recovery_file_dest                                                                     2
C:\Oracle\app\rabraghib\fast_recovery_area
C:\Oracle\app\rabraghib\fast_recovery_area
NONE                                                                                                                                                                                                                                                            FALSE     FALSE IMMEDIATE FALSE FALSE
FALSE      FALSE FALSE TRUE  default database recovery file location
                                                                                                                                                                                                                                                                3387568471          0

      2084 db_recovery_file_dest_size                                                                6
8657043456
8256M
0                                                                                                                                                                                                                                                               FALSE     FALSE IMMEDIATE FALSE FALSE
FALSE      FALSE FALSE TRUE  database recovery files size limit
                                                                                                                                                                                                                                                                1541539076          0

      2086 standby_file_management                                                                   2
MANUAL
MANUAL
MANUAL                                                                                                                                                                                                                                                          TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE if auto then files are created/dropped automatically on standby
                                                                                                                                                                                                                                                                3958066716          0

      2186 db_unrecoverable_scn_tracking                                                             1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Track nologging SCN in controlfile
                                                                                                                                                                                                                                                                1772971972          0

      2191 thread                                                                                    3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Redo thread to mount
                                                                                                                                                                                                                                                                2684606808          0

      2199 enabled_PDBs_on_standby                                                                   2
*
*
*                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE List of Enabled PDB patterns
                                                                                                                                                                                                                                                                4147752604          0

      2202 fast_start_io_target                                                                      3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE TRUE  FALSE Upper bound on recovery reads
                                                                                                                                                                                                                                                                1445495989          0

      2203 fast_start_mttr_target                                                                    3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE MTTR target in seconds
                                                                                                                                                                                                                                                                3666596407          0

      2210 log_checkpoints_to_alert                                                                  1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE log checkpoint begin/end to alert file
                                                                                                                                                                                                                                                                1565101272          0

      2211 db_lost_write_protect                                                                     2
NONE

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
NONE
NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE enable lost write detection
                                                                                                                                                                                                                                                                1160013993          0

      2232 recovery_parallelism                                                                      3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE number of server processes to use for parallel recovery
                                                                                                                                                                                                                                                                4261073806          0

      2315 enable_goldengate_replication                                                             1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE FALSE
FALSE      FALSE FALSE FALSE goldengate replication enabled
                                                                                                                                                                                                                                                                1531782384          0

      2353 inmemory_adg_enabled                                                                      1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Enable IMC support on ADG
                                                                                                                                                                                                                                                                 855648782          0

      2384 db_flashback_retention_target                                                             3
1440
1440
1440                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE FALSE
FALSE      FALSE FALSE FALSE Maximum Flashback Database log retention time in minutes.
                                                                                                                                                                                                                                                                2211957778          0

      2524 data_transfer_cache_size                                                                  6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Size of data transfer cache
                                                                                                                                                                                                                                                                2667697950          0

      2532 enable_imc_with_mira                                                                      1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE enable IMC with  multi instance redo apply
                                                                                                                                                                                                                                                                 585287948          0

      2544 adg_account_info_tracking                                                                 2
LOCAL
LOCAL
LOCAL                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE ADG user account info tracked in standby(LOCAL) or in Primary(GLOBAL)
                                                                                                                                                                                                                                                                3484866638          0

      2545 adg_redirect_dml                                                                          1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Enable DML Redirection from ADG
                                                                                                                                                                                                                                                                1230296824          0

      2547 dml_locks                                                                                 3
8588
8588
                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE dml locks - one for each table modified in a transaction
                                                                                                                                                                                                                                                                1576699050          0

      2552 replication_dependency_tracking                                                           1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE tracking dependency for Replication parallel propagation
                                                                                                                                                                                                                                                                2475358177          0

      2561 transactions                                                                              3
2147
2147
                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE max. number of concurrent active transactions
                                                                                                                                                                                                                                                                 812710636          0

      2562 transactions_per_rollback_segment                                                         3
5
5
5                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE number of active transactions per rollback segment

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
                                                                                                                                                                                                                                                                2728085332          0

      2573 temp_undo_enabled                                                                         1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE is temporary undo enabled
                                                                                                                                                                                                                                                                2961108249          0

      2583 rollback_segments                                                                         2


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE undo segment list
                                                                                                                                                                                                                                                                1884290623          0

      2585 undo_management                                                                           2
AUTO
AUTO
AUTO                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE instance runs in SMU mode if TRUE, else in RBU mode
                                                                                                                                                                                                                                                                1401409411          0

      2589 undo_tablespace                                                                           2
UNDOTBS1
UNDOTBS1
NONE                                                                                                                                                                                                                                                            FALSE     FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  use/switch undo tablespace
                                                                                                                                                                                                                                                                2692150816          0

      2598 undo_retention                                                                            3
900
900
900                                                                                                                                                                                                                                                             TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE undo retention in seconds
                                                                                                                                                                                                                                                                3327480172          0

      2606 fast_start_parallel_rollback                                                              2
LOW
LOW
LOW                                                                                                                                                                                                                                                             TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE max number of parallel recovery slaves that may be used
                                                                                                                                                                                                                                                                1116456128          0

      2608 resumable_timeout                                                                         3
0
0
0                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE set resumable_timeout
                                                                                                                                                                                                                                                                3544280463          0

      2685 instance_number                                                                           3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE TRUE  instance number
                                                                                                                                                                                                                                                                3331028598          0

      2771 heat_map                                                                                  2
OFF
OFF
OFF                                                                                                                                                                                                                                                             TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE ILM Heatmap Tracking
                                                                                                                                                                                                                                                                 557025825          0

      2793 inmemory_size                                                                             6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE size in bytes of in-memory area
                                                                                                                                                                                                                                                                2061531072          0

      2794 inmemory_xmem_size                                                                        6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE size in bytes of in-memory xmem area
                                                                                                                                                                                                                                                                2723349649          0

      2803 inmemory_prefer_xmem_memcompress                                                          2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Prefer to store tables with given memcompress levels in xmem
                                                                                                                                                                                                                                                                3157231085          0

      2804 inmemory_prefer_xmem_priority                                                             2

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Prefer to store tables with given priority levels in xmem
                                                                                                                                                                                                                                                                3014816868          0

      2827 allow_rowid_column_type                                                                   1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Allow creation of rowid column
                                                                                                                                                                                                                                                                2475532286          0

      2831 db_block_checking                                                                         2
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE header checking and data and index block checking
                                                                                                                                                                                                                                                                1476124072          0

      2836 recyclebin                                                                                2
on
on
on                                                                                                                                                                                                                                                              TRUE      TRUE  DEFERRED  TRUE  TRUE
FALSE      FALSE FALSE FALSE recyclebin processing
                                                                                                                                                                                                                                                                4276141125          0

      2893 db_index_compression_inheritance                                                          2
NONE
NONE
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE options for table or tablespace level compression inheritance
                                                                                                                                                                                                                                                                 702102530          0

      2998 db_securefile                                                                             2
PREFERRED
PREFERRED
PERMITTED                                                                                                                                                                                                                                                       TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE permit securefile storage during lob creation
                                                                                                                                                                                                                                                                3201873517          0

      3035 inmemory_clause_default                                                                   2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Default in-memory clause for new tables
                                                                                                                                                                                                                                                                2908041815          0

      3036 inmemory_force                                                                            2
DEFAULT
DEFAULT
DEFAULT                                                                                                                                                                                                                                                         TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Force tables to be in-memory or not
                                                                                                                                                                                                                                                                1497834589          0

      3037 inmemory_query                                                                            2
ENABLE
ENABLE
ENABLE                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Specifies whether in-memory queries are allowed
                                                                                                                                                                                                                                                                2615592267          0

      3040 inmemory_expressions_usage                                                                2
ENABLE
ENABLE
ENABLE                                                                                                                                                                                                                                                          TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Controls which In-Memory Expressions are populated in-memory
                                                                                                                                                                                                                                                                 619630228          0

      3041 inmemory_virtual_columns                                                                  2
MANUAL
MANUAL
MANUAL                                                                                                                                                                                                                                                          TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Controls which user-defined virtual columns are stored in-memory
                                                                                                                                                                                                                                                                3211758405          0

      3057 inmemory_max_populate_servers                                                             3
0
0
65535                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE maximum inmemory populate servers
                                                                                                                                                                                                                                                                 294396442          0

      3059 inmemory_trickle_repopulate_servers_percent                                               3
1
1
1                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
FALSE      FALSE FALSE FALSE inmemory trickle repopulate servers percent
                                                                                                                                                                                                                                                                1428503803          0

      3126 inmemory_optimized_arithmetic                                                             2
DISABLE
DISABLE
DISABLE                                                                                                                                                                                                                                                         TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Controls whether or not DSBs are stored in-memory
                                                                                                                                                                                                                                                                1107040518          0

      3169 inmemory_automatic_level                                                                  2
OFF
OFF
OFF                                                                                                                                                                                                                                                             TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Enable Automatic In-Memory management
                                                                                                                                                                                                                                                                3486375999          0

      3272 create_stored_outlines                                                                    2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE create stored outlines for DML statements
                                                                                                                                                                                                                                                                4265209363          0

      3276 serial_reuse                                                                              2
disable
disable
disable                                                                                                                                                                                                                                                         TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE reuse the frame segments
                                                                                                                                                                                                                                                                 319631122          0

      3286 ldap_directory_access                                                                     2
NONE
NONE
NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE RDBMS's LDAP access option
                                                                                                                                                                                                                                                                 366357953          0

      3288 ldap_directory_sysauth                                                                    2
no
no
no                                                                                                                                                                                                                                                              TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE TRUE  OID usage parameter
                                                                                                                                                                                                                                                                3590721065          0

      3289 os_roles                                                                                  1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE retrieve roles from the operating system
                                                                                                                                                                                                                                                                3783461165          0

      3290 rdbms_server_dn                                                                           2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE RDBMS's Distinguished Name
                                                                                                                                                                                                                                                                3271017715          0

      3293 remote_os_authent                                                                         1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE allow non-secure remote clients to use auto-logon accounts
                                                                                                                                                                                                                                                                1794288875          0

      3294 remote_os_roles                                                                           1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE allow non-secure remote clients to use os roles
                                                                                                                                                                                                                                                                1402234932          0

      3296 sec_case_sensitive_logon                                                                  1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE TRUE  FALSE case sensitive password enabled for logon
                                                                                                                                                                                                                                                                1474075370          0

      3302 remote_login_passwordfile                                                                 2
EXCLUSIVE
EXCLUSIVE
exclusive                                                                                                                                                                                                                                                       FALSE     FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE TRUE  password file usage parameter
                                                                                                                                                                                                                                                                3127891494          0


       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
      3303 license_max_users                                                                         3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE maximum number of named users that can be created in the database
                                                                                                                                                                                                                                                                 849023886          0

      3309 audit_sys_operations                                                                      1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE enable sys auditing
                                                                                                                                                                                                                                                                2991425711          0

      3315 DBFIPS_140                                                                                1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Enable use of crypographic libraries in FIPS mode, public
                                                                                                                                                                                                                                                                2966734791          0

      3316 one_step_plugin_for_pdb_with_tde                                                          1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Facilitate one-step plugin for PDB with TDE encrypted data
                                                                                                                                                                                                                                                                 911791935          0

      3317 external_keystore_credential_location                                                     2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE external keystore credential location
                                                                                                                                                                                                                                                                3445623151          0

      3338 unified_audit_sga_queue_size                                                              3
1048576
1048576
1048576                                                                                                                                                                                                                                                         TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE Size of Unified audit SGA Queue
                                                                                                                                                                                                                                                                3223615522          0

      3348 wallet_root                                                                               2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE wallet root instance initialization parameter
                                                                                                                                                                                                                                                                 335793798          0

      3349 tde_configuration                                                                         2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Per-PDB configuration for Transparent Data Encryption
                                                                                                                                                                                                                                                                2363583331          0

      3351 db_domain                                                                                 2


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE TRUE  directory part of global database name stored with CREATE DATABASE
                                                                                                                                                                                                                                                                2669961844          0

      3352 global_names                                                                              1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE enforce that database links have same name as remote database
                                                                                                                                                                                                                                                                2700405834          0

      3353 distributed_lock_timeout                                                                  3
60
60
60                                                                                                                                                                                                                                                              TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE number of seconds a distributed transaction waits for a lock
                                                                                                                                                                                                                                                                 842900040          0

      3356 commit_point_strength                                                                     3
1
1
1                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE Bias this node has toward not preparing in a two-phase commit
                                                                                                                                                                                                                                                                2235849826          0

      3359 global_txn_processes                                                                      3
1
1

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
1                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE number of background global transaction processes to start
                                                                                                                                                                                                                                                                1426614060          0

      3370 instance_name                                                                             2
dba
dba
                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE instance name supported by the instance
                                                                                                                                                                                                                                                                2256857119          0

      3371 dispatchers                                                                               2
(PROTOCOL=TCP) (SERVICE=DBAXDB)
(PROTOCOL=TCP) (SERVICE=DBAXDB)
                                                                                                                                                                                                                                                                FALSE     FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE specifications of dispatchers
                                                                                                                                                                                                                                                                2044337135          0

      3372 shared_servers                                                                            3
1
1
4294967294                                                                                                                                                                                                                                                      TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  number of shared servers to start up
                                                                                                                                                                                                                                                                3176325557          0

      3373 max_shared_servers                                                                        3


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE max number of shared servers
                                                                                                                                                                                                                                                                2826600650          0

      3374 max_dispatchers                                                                           3


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE max number of dispatchers
                                                                                                                                                                                                                                                                1521154394          0

      3375 circuits                                                                                  3


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE max number of circuits
                                                                                                                                                                                                                                                                4176376279          0

      3376 shared_server_sessions                                                                    3


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE max number of shared server sessions
                                                                                                                                                                                                                                                                3395071916          0

      3392 use_dedicated_broker                                                                      1
FALSE
FALSE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Use dedicated connection broker
                                                                                                                                                                                                                                                                3036393081          0

      3395 connection_brokers                                                                        2
((TYPE=DEDICATED)(BROKERS=1)), ((TYPE=EMON)(BROKERS=1))
((TYPE=DEDICATED)(BROKERS=1)), ((TYPE=EMON)(BROKERS=1))
                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE connection brokers specification
connection_brokers default value                                                                                                                                                                                                                                1187202324          0

      3399 local_listener                                                                            2
LISTENER_DBA
LISTENER_DBA
                                                                                                                                                                                                                                                                FALSE     FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE local listener
                                                                                                                                                                                                                                                                1166810346          0

      3400 forward_listener                                                                          2


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE forward listener
                                                                                                                                                                                                                                                                1488102093          0

      3401 remote_listener                                                                           2


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  remote listener
                                                                                                                                                                                                                                                                3804628476          0

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------

      3402 listener_networks                                                                         2


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE listener registration networks
                                                                                                                                                                                                                                                                 131162088          0

      3407 cursor_space_for_time                                                                     1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE TRUE  FALSE use more memory in order to get faster execution
                                                                                                                                                                                                                                                                4277774490          0

      3408 session_cached_cursors                                                                    3
50
50
50                                                                                                                                                                                                                                                              TRUE      TRUE  DEFERRED  TRUE  TRUE
FALSE      FALSE FALSE FALSE Number of cursors to cache in a session.
                                                                                                                                                                                                                                                                 766615249          0

      3420 remote_dependencies_mode                                                                  2
TIMESTAMP
TIMESTAMP
timestamp                                                                                                                                                                                                                                                       TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE remote-procedure-call dependencies mode parameter
                                                                                                                                                                                                                                                                3590465749          0

      3421 smtp_out_server                                                                           2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE utl_smtp server and port configuration parameter
                                                                                                                                                                                                                                                                3248157648          0

      3423 plsql_v2_compatibility                                                                    1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE TRUE  FALSE PL/SQL version 2.x compatibility flag
                                                                                                                                                                                                                                                                3179637611          0

      3425 plsql_warnings                                                                            2
DISABLE:ALL
DISABLE:ALL
NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE PL/SQL compiler warnings settings
PL/SQL warnings at init.ora                                                                                                                                                                                                                                     1215950514          0

      3426 plsql_code_type                                                                           2
INTERPRETED
INTERPRETED
INTERPRETED                                                                                                                                                                                                                                                     TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE PL/SQL code-type
                                                                                                                                                                                                                                                                2972627138          0

      3428 plsql_debug                                                                               1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE TRUE  FALSE PL/SQL debug
                                                                                                                                                                                                                                                                2795594338          0

      3429 plsql_optimize_level                                                                      3
2
2
2                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE PL/SQL optimize level
                                                                                                                                                                                                                                                                 818269884          0

      3430 plsql_ccflags                                                                             2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE PL/SQL ccflags
                                                                                                                                                                                                                                                                2398569109          0

      3432 plscope_settings                                                                          2
IDENTIFIERS:NONE
IDENTIFIERS:NONE
IDENTIFIERS:NONE                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE plscope_settings controls the compile time collection, cross reference, and storage of PL/SQL source code identifier and SQL statement data
                                                                                                                                                                                                                                                                3026899342          0

      3437 permit_92_wrap_format                                                                     1
TRUE

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE allow 9.2 or older wrap format in PL/SQL
                                                                                                                                                                                                                                                                3263158038          0

      3439 java_jit_enabled                                                                          1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Java VM JIT enabled
                                                                                                                                                                                                                                                                3091533831          0

      3440 java_restrict                                                                             2
none
none
none                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Restrict Java VM Access
                                                                                                                                                                                                                                                                3776423980          0

      3441 job_queue_processes                                                                       3
320
320
4000                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maximum number of job queue slave processes
job queue processes default tuning                                                                                                                                                                                                                              1663833312          0

      3443 scheduler_follow_pdbtz                                                                    1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Make scheduler objects follow PDB TZ
                                                                                                                                                                                                                                                                3752450639          0

      3447 parallel_min_percent                                                                      3
0
0
0                                                                                                                                                                                                                                                               TRUE      TRUE  FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE minimum percent of threads required for parallel query
                                                                                                                                                                                                                                                                2166267089          0

      3453 create_bitmap_area_size                                                                   3
8388608
8388608
8388608                                                                                                                                                                                                                                                         TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE size of create bitmap buffer for bitmap index
                                                                                                                                                                                                                                                                2520699331          0

      3454 bitmap_merge_area_size                                                                    3
1048576
1048576
1048576                                                                                                                                                                                                                                                         TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE maximum memory allow for BITMAP MERGE
                                                                                                                                                                                                                                                                1575972631          0

      3458 cursor_sharing                                                                            2
EXACT
EXACT
EXACT                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE cursor sharing mode
                                                                                                                                                                                                                                                                3355675594          0

      3467 result_cache_mode                                                                         2
MANUAL
MANUAL
MANUAL                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE result cache operator usage mode
                                                                                                                                                                                                                                                                 866827446          0

      3497 parallel_min_servers                                                                      3
32
32
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE minimum parallel query servers per instance
                                                                                                                                                                                                                                                                 759236997          0

      3498 parallel_max_servers                                                                      3
320
320
                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maximum parallel query servers per instance
                                                                                                                                                                                                                                                                3629921023          0

      3503 parallel_instance_group                                                                   2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE instance group to use for all parallel operations

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
                                                                                                                                                                                                                                                                1634530335          0

      3512 parallel_execution_message_size                                                           3
16384
16384
                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE message buffer size for parallel execution
                                                                                                                                                                                                                                                                 502422959          0

      3524 hash_area_size                                                                            3
131072
131072
0                                                                                                                                                                                                                                                               TRUE      TRUE  FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE size of in-memory hash work area
                                                                                                                                                                                                                                                                3018060907          0

      3560 private_temp_table_prefix                                                                 2
ORA$PTT_
ORA$PTT_
ORA$PTT_                                                                                                                                                                                                                                                        TRUE      FALSE DEFERRED  TRUE  TRUE
FALSE      FALSE FALSE FALSE Private temporary table prefix
                                                                                                                                                                                                                                                                3584456969          0

      3564 result_cache_max_size                                                                     6
44826624
43776K
1                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maximum amount of memory to be used by the cache
                                                                                                                                                                                                                                                                4221019766          0

      3565 result_cache_max_result                                                                   3
5
5
5                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maximum result size as percent of cache size
                                                                                                                                                                                                                                                                4174962580          0

      3566 result_cache_remote_expiration                                                            3
0
0
0                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE maximum life time (min) for any result using a remote object
                                                                                                                                                                                                                                                                2062733047          0

      3609 unified_audit_systemlog                                                                   1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE Windows event log for Unified Audit
                                                                                                                                                                                                                                                                1480938780          0

      3610 audit_file_dest                                                                           2
C:\ORACLE\APP\RABRAGHIB\ADMIN\DBA\ADUMP
C:\ORACLE\APP\RABRAGHIB\ADMIN\DBA\ADUMP
%ORACLE_BASE%\admin\%ORACLE_SID%\adump                                                                                                                                                                                                                          FALSE     FALSE DEFERRED  FALSE TRUE
FALSE      FALSE FALSE FALSE Directory in which auditing files are to reside
                                                                                                                                                                                                                                                                2188534560          0

      3612 shadow_core_dump                                                                          2
none
none
none                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Core Size for Shadow Processes
                                                                                                                                                                                                                                                                  89911312          0

      3613 background_core_dump                                                                      2
partial
partial
partial                                                                                                                                                                                                                                                         TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Core Size for Background Processes
                                                                                                                                                                                                                                                                1863643544          0

      3614 background_dump_dest                                                                      2
C:\ORACLE\PRODUCT\19C\DBHOME_1\RDBMS\TRACE
C:\ORACLE\PRODUCT\19C\DBHOME_1\RDBMS\TRACE
?#\RDBMS\TRACE                                                                                                                                                                                                                                                  TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE TRUE  FALSE Detached process dump directory
                                                                                                                                                                                                                                                                3665100166          0

      3615 user_dump_dest                                                                            2
C:\ORACLE\PRODUCT\19C\DBHOME_1\RDBMS\TRACE
C:\ORACLE\PRODUCT\19C\DBHOME_1\RDBMS\TRACE
?#\RDBMS\TRACE                                                                                                                                                                                                                                                  TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE TRUE  FALSE User process dump directory
                                                                                                                                                                                                                                                                2332088509          0

      3616 core_dump_dest                                                                            2

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
C:\Oracle\app\rabraghib\diag\rdbms\dba\dba\cdump
C:\Oracle\app\rabraghib\diag\rdbms\dba\dba\cdump
?#\RDBMS\TRACE                                                                                                                                                                                                                                                  TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Core dump directory
                                                                                                                                                                                                                                                                  18033226          0

      3622 resource_manage_goldengate                                                                1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE goldengate resource manager enabled
                                                                                                                                                                                                                                                                1718176322          0

      3624 object_cache_optimal_size                                                                 3
10240000
10240000
10240000                                                                                                                                                                                                                                                        TRUE      TRUE  DEFERRED  TRUE  TRUE
FALSE      FALSE FALSE FALSE optimal size of the user session's object cache in bytes
                                                                                                                                                                                                                                                                2564444157          0

      3625 object_cache_max_size_percent                                                             3
10
10
10                                                                                                                                                                                                                                                              TRUE      TRUE  DEFERRED  TRUE  TRUE
FALSE      FALSE FALSE FALSE percentage of maximum size over optimal of the user session's object cache
                                                                                                                                                                                                                                                                3695573432          0

      3627 lob_signature_enable                                                                      1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE enable lob signature
                                                                                                                                                                                                                                                                2805186386          0

      3630 session_max_open_files                                                                    3
10
10
10                                                                                                                                                                                                                                                              TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE maximum number of open files allowed per session
                                                                                                                                                                                                                                                                3334892241          0

      3638 open_links                                                                                3
4
4
4                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE max # open links per session
                                                                                                                                                                                                                                                                3842870833          0

      3639 open_links_per_instance                                                                   3
4
4
4                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE max # open links per instance
                                                                                                                                                                                                                                                                1931961830          0

      3644 commit_write                                                                              2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE TRUE  FALSE transaction commit log write behaviour
                                                                                                                                                                                                                                                                4194277916          0

      3645 commit_wait                                                                               2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE transaction commit log wait behaviour
                                                                                                                                                                                                                                                                3338003716          0

      3646 commit_logging                                                                            2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE transaction commit log write behaviour
                                                                                                                                                                                                                                                                1056517785          0

      3648 optimizer_features_enable                                                                 2
19.1.0
19.1.0
19.1.0                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE optimizer plan compatibility parameter
                                                                                                                                                                                                                                                                2759770534          0

      3649 fixed_date                                                                                2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
FALSE      FALSE FALSE FALSE fixed SYSDATE value
                                                                                                                                                                                                                                                                  48917745          0

      3650 audit_trail                                                                               2
DB
DB
none                                                                                                                                                                                                                                                            FALSE     FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE enable system auditing
                                                                                                                                                                                                                                                                4289193100          0

      3651 sort_area_size                                                                            3
65536
65536
65536                                                                                                                                                                                                                                                           TRUE      TRUE  DEFERRED  TRUE  TRUE
FALSE      FALSE FALSE FALSE size of in-memory sort work area
                                                                                                                                                                                                                                                                2099108347          0

      3652 sort_area_retained_size                                                                   3
0
0
0                                                                                                                                                                                                                                                               TRUE      TRUE  DEFERRED  TRUE  TRUE
FALSE      FALSE FALSE FALSE size of in-memory sort work area retained between fetch calls
                                                                                                                                                                                                                                                                3312265650          0

      3667 cell_offload_processing                                                                   1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE enable SQL processing offload to cells
                                                                                                                                                                                                                                                                3671696352          0

      3670 cell_offload_decryption                                                                   1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE enable SQL processing offload of encrypted data to cells
                                                                                                                                                                                                                                                                1760070659          0

      3671 cell_offload_parameters                                                                   2


NONE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Additional cell offload parameters
                                                                                                                                                                                                                                                                2383178748          0

      3672 cell_offload_compaction                                                                   2
ADAPTIVE
ADAPTIVE
ADAPTIVE                                                                                                                                                                                                                                                        TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Cell packet compaction strategy
                                                                                                                                                                                                                                                                3388561534          0

      3673 cell_offload_plan_display                                                                 2
AUTO
AUTO
AUTO                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Cell offload explain plan display
                                                                                                                                                                                                                                                                1313668841          0

      3678 db_name                                                                                   2
DBA
DBA
NONE                                                                                                                                                                                                                                                            FALSE     FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE TRUE  database name specified in CREATE DATABASE
                                                                                                                                                                                                                                                                 704871292          0

      3679 db_unique_name                                                                            2
DBA
DBA
NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE TRUE  Database Unique Name
                                                                                                                                                                                                                                                                2994684304          0

      3680 open_cursors                                                                              3
300
300
50                                                                                                                                                                                                                                                              FALSE     FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  max # cursors per session
                                                                                                                                                                                                                                                                4033294835          0

      3681 ifile                                                                                     4


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE include file in init.ora
                                                                                                                                                                                                                                                                 636214420          0


       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
      3682 sql_trace                                                                                 1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE TRUE  FALSE enable SQL trace
                                                                                                                                                                                                                                                                 750089050          0

      3683 os_authent_prefix                                                                         2
OPS$
OPS$
OPS$                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE prefix for auto-logon accounts
                                                                                                                                                                                                                                                                4201741605          0

      3685 optimizer_mode                                                                            2
ALL_ROWS
ALL_ROWS
all_rows                                                                                                                                                                                                                                                        TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE optimizer mode
                                                                                                                                                                                                                                                                 487657984          0

      3690 sql92_security                                                                            1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE require select privilege for searched update/delete
                                                                                                                                                                                                                                                                2745708589          0

      3693 blank_trimming                                                                            1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE blank trimming semantics parameter
                                                                                                                                                                                                                                                                1367606241          0

      3700 star_transformation_enabled                                                               2
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  enable the use of star transformation
                                                                                                                                                                                                                                                                1860374294          0

      3744 parallel_degree_policy                                                                    2
MANUAL
MANUAL
MANUAL                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE policy used to compute the degree of parallelism (MANUAL/LIMITED/AUTO/ADAPTIVE)
                                                                                                                                                                                                                                                                1979359697          0

      3754 parallel_adaptive_multi_user                                                              1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE TRUE  FALSE enable adaptive setting of degree for multiple user streams
                                                                                                                                                                                                                                                                1602823864          0

      3755 parallel_threads_per_cpu                                                                  3
1
1
1                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE number of parallel execution threads per CPU
                                                                                                                                                                                                                                                                1020981983          0

      3781 optimizer_index_cost_adj                                                                  3
100
100
100                                                                                                                                                                                                                                                             TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE optimizer index cost adjustment
                                                                                                                                                                                                                                                                3753899412          0

      3782 optimizer_index_caching                                                                   3
0
0
0                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE optimizer percent index caching
                                                                                                                                                                                                                                                                 699019442          0

      3794 query_rewrite_enabled                                                                     2
TRUE
TRUE
true                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE allow rewrite of queries using materialized views if enabled
                                                                                                                                                                                                                                                                3941771694          0

      3795 query_rewrite_integrity                                                                   2
enforced
enforced

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
enforced                                                                                                                                                                                                                                                        TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE perform rewrite using materialized views with desired integrity
                                                                                                                                                                                                                                                                 485484145          0

      3853 pga_aggregate_target                                                                      6
2980052992
2842M
0                                                                                                                                                                                                                                                               FALSE     FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE TRUE  Target size for the aggregate PGA memory consumed by the instance
                                                                                                                                                                                                                                                                2184567208          0

      3856 workarea_size_policy                                                                      2
AUTO
AUTO
AUTO                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE policy used to size SQL working areas (MANUAL/AUTO)
                                                                                                                                                                                                                                                                4004437305          0

      3881 optimizer_dynamic_sampling                                                                3
2
2
2                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE optimizer dynamic sampling
                                                                                                                                                                                                                                                                 549852465          0

      3911 statistics_level                                                                          2
TYPICAL
TYPICAL
TYPICAL                                                                                                                                                                                                                                                         TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE statistics level
                                                                                                                                                                                                                                                                3696230136          0

      3931 cursor_bind_capture_destination                                                           2
memory+disk
memory+disk
memory+disk                                                                                                                                                                                                                                                     TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Allowed destination for captured bind variables
                                                                                                                                                                                                                                                                 766397948          0

      3949 skip_unusable_indexes                                                                     1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE skip unusable indexes if set to TRUE
                                                                                                                                                                                                                                                                3916780315          0

      3987 optimizer_ignore_hints                                                                    1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE enables the embedded hints to be ignored
                                                                                                                                                                                                                                                                3499641983          0

      4040 optimizer_secure_view_merging                                                             1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE optimizer secure view merging and predicate pushdown/movearound
                                                                                                                                                                                                                                                                2261060089          0

      4084 ddl_lock_timeout                                                                          3
0
0
0                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE timeout to restrict the time that ddls wait for dml lock
                                                                                                                                                                                                                                                                2606707053          0

      4086 deferred_segment_creation                                                                 1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE defer segment creation to first insert
                                                                                                                                                                                                                                                                2736380908          0

      4094 optimizer_use_pending_statistics                                                          1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Control whether to use optimizer pending statistics
                                                                                                                                                                                                                                                                 244859984          0

      4098 optimizer_capture_sql_plan_baselines                                                      1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE automatic capture of SQL plan baselines for repeatable statements
                                                                                                                                                                                                                                                                 147559078          0

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------

      4099 optimizer_use_sql_plan_baselines                                                          1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE use of SQL plan baselines for captured sql statements
                                                                                                                                                                                                                                                                2379667345          0

      4126 parallel_min_time_threshold                                                               2
AUTO
AUTO
AUTO                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE threshold above which a plan is a candidate for parallelization (in seconds)
                                                                                                                                                                                                                                                                1842587524          0

      4128 parallel_degree_limit                                                                     2
CPU
CPU
CPU                                                                                                                                                                                                                                                             TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE limit placed on degree of parallelism
                                                                                                                                                                                                                                                                3004872640          0

      4129 parallel_force_local                                                                      1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE force single instance execution
                                                                                                                                                                                                                                                                1406010451          0

      4136 optimizer_use_invisible_indexes                                                           1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Usage of invisible indexes (TRUE/FALSE)
                                                                                                                                                                                                                                                                1348858726          0

      4160 dst_upgrade_insert_conv                                                                   1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Enables/Disables internal conversions during DST upgrade
                                                                                                                                                                                                                                                                2379457992          0

      4165 parallel_servers_target                                                                   3
128
128
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE instance target in terms of number of parallel servers
                                                                                                                                                                                                                                                                3701086916          0

      4211 max_string_size                                                                           2
STANDARD
STANDARD
STANDARD                                                                                                                                                                                                                                                        TRUE      FALSE IMMEDIATE TRUE  FALSE
FALSE      FALSE FALSE FALSE controls maximum size of VARCHAR2, NVARCHAR2, and RAW types in SQL
                                                                                                                                                                                                                                                                 832604811          0

      4239 optimizer_adaptive_reporting_only                                                         1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE use reporting-only mode for adaptive optimizations
                                                                                                                                                                                                                                                                3779184761          0

      4270 optimizer_adaptive_plans                                                                  1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE controls all types of adaptive plans
                                                                                                                                                                                                                                                                2052942567          0

      4330 optimizer_inmemory_aware                                                                  1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE optimizer in-memory columnar awareness
                                                                                                                                                                                                                                                                4101747567          0

      4374 cursor_invalidation                                                                       2
IMMEDIATE
IMMEDIATE
IMMEDIATE                                                                                                                                                                                                                                                       TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE default for DDL cursor invalidation semantics
                                                                                                                                                                                                                                                                 233636923          0

      4379 approx_for_aggregation                                                                    1
FALSE

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Replace exact aggregation with approximate aggregation
                                                                                                                                                                                                                                                                1811015687          0

      4380 approx_for_count_distinct                                                                 1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Replace count distinct with approx_count_distinct
                                                                                                                                                                                                                                                                  30269921          0

      4412 approx_for_percentile                                                                     2
none
none
none                                                                                                                                                                                                                                                            TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Replace percentile_* with approx_percentile
                                                                                                                                                                                                                                                                 855482260          0

      4426 optimizer_adaptive_statistics                                                             1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE controls all types of adaptive statistics
                                                                                                                                                                                                                                                                2479624794          0

      4444 optimizer_ignore_parallel_hints                                                           1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE enables embedded parallel hints to be ignored
                                                                                                                                                                                                                                                                1469908346          0

      4452 parallel_min_degree                                                                       2
1
1
1                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE controls the minimum DOP computed by Auto DOP
                                                                                                                                                                                                                                                                 564144041          0

      4502 sec_protocol_error_trace_action                                                           2
TRACE
TRACE
TRACE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE TTC protocol error action
                                                                                                                                                                                                                                                                1358668447          0

      4503 sec_protocol_error_further_action                                                         2
(DROP,3)
(DROP,3)
(DROP,3)                                                                                                                                                                                                                                                        TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE TTC protocol error continue action
                                                                                                                                                                                                                                                                3049131826          0

      4505 sec_max_failed_login_attempts                                                             3
3
3
3                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE maximum number of failed login attempts on a connection
                                                                                                                                                                                                                                                                 121837060          0

      4506 sec_return_server_release_banner                                                          1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE whether the server retruns the complete version information
                                                                                                                                                                                                                                                                3794764196          0

      4509 enable_ddl_logging                                                                        1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE enable ddl logging
                                                                                                                                                                                                                                                                2442221836          0

      4512 client_result_cache_size                                                                  6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE client result cache max size in bytes
                                                                                                                                                                                                                                                                3890547889          0

      4513 client_result_cache_lag                                                                   6
3000
3000
3000                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE client result cache maximum lag in milliseconds

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
                                                                                                                                                                                                                                                                1078110587          0

      4541 outbound_dblink_protocols                                                                 2
ALL
ALL
ALL                                                                                                                                                                                                                                                             TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Outbound DBLINK Protocols allowed
                                                                                                                                                                                                                                                                3411337539          0

      4542 allow_global_dblinks                                                                      1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE LDAP lookup for DBLINKS
                                                                                                                                                                                                                                                                 861057877          0

      4549 client_statistics_level                                                                   2
TYPICAL
TYPICAL
TYPICAL                                                                                                                                                                                                                                                         TRUE      FALSE DEFERRED  FALSE TRUE
FALSE      FALSE FALSE FALSE Client Statistics Level
                                                                                                                                                                                                                                                                3743616278          0

      4561 aq_tm_processes                                                                           3
1
1
1                                                                                                                                                                                                                                                               TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE number of AQ Time Managers to start
                                                                                                                                                                                                                                                                2948523121          0

      4630 hs_autoregister                                                                           1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE enable automatic server DD updates in HS agent self-registration
                                                                                                                                                                                                                                                                3959246632          0

      4633 xml_db_events                                                                             2
enable
enable
enable                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE are XML DB events enabled
                                                                                                                                                                                                                                                                2688671432          0

      4634 dg_broker_start                                                                           1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE FALSE FALSE
FALSE      FALSE FALSE FALSE start Data Guard broker (DMON process)
                                                                                                                                                                                                                                                                2843461333          0

      4635 dg_broker_config_file1                                                                    2
C:\ORACLE\PRODUCT\19C\DBHOME_1\DATABASE\DR1DBA.DAT
C:\ORACLE\PRODUCT\19C\DBHOME_1\DATABASE\DR1DBA.DAT
                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE data guard broker configuration file #1
                                                                                                                                                                                                                                                                2265440370          0

      4636 dg_broker_config_file2                                                                    2
C:\ORACLE\PRODUCT\19C\DBHOME_1\DATABASE\DR2DBA.DAT
C:\ORACLE\PRODUCT\19C\DBHOME_1\DATABASE\DR2DBA.DAT
                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE data guard broker configuration file #2
                                                                                                                                                                                                                                                                2561076650          0

      4648 olap_page_pool_size                                                                       6
0
0
0                                                                                                                                                                                                                                                               TRUE      TRUE  DEFERRED  TRUE  TRUE
FALSE      FALSE FALSE FALSE size of the olap page pool in bytes
                                                                                                                                                                                                                                                                3715775675          0

      4755 asm_diskstring                                                                            2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE disk set locations for discovery
                                                                                                                                                                                                                                                                2084877408          0

      4757 asm_preferred_read_failure_groups                                                         2


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE TRUE  FALSE preferred read failure groups
                                                                                                                                                                                                                                                                1510746396          0

      4951 control_management_pack_access                                                            2

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
DIAGNOSTIC+TUNING
DIAGNOSTIC+TUNING
DIAGNOSTIC+TUNING                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE declares which manageability packs are enabled
                                                                                                                                                                                                                                                                1240641681          0

      4977 awr_pdb_autoflush_enabled                                                                 1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Enable/Disable AWR automatic PDB flushing
                                                                                                                                                                                                                                                                 944458775          0

      4978 awr_pdb_max_parallel_slaves                                                               3
10
10
10                                                                                                                                                                                                                                                              TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE maximum concurrent AWR PDB MMON slaves per instance
                                                                                                                                                                                                                                                                 170462395          0

      4981 awr_snapshot_time_offset                                                                  3
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Setting for AWR Snapshot Time Offset
                                                                                                                                                                                                                                                                3285753433          0

      4990 sqltune_category                                                                          2
DEFAULT
DEFAULT
DEFAULT                                                                                                                                                                                                                                                         TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Category qualifier for applying hintsets
                                                                                                                                                                                                                                                                 161860720          0

      5028 autotask_max_active_pdbs                                                                  3
2
2
2                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Setting for Autotask Maximum Maintenance PDBs
                                                                                                                                                                                                                                                                 193966638          0

      5029 enable_automatic_maintenance_pdb                                                          1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Enable/Disable Automated Maintenance for Non-Root PDB
                                                                                                                                                                                                                                                                 229256255          0

      5062 spatial_vector_acceleration                                                               1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE enable spatial vector acceleration
                                                                                                                                                                                                                                                                1203174869          0

      5066 diagnostic_dest                                                                           2
C:\ORACLE\APP\RABRAGHIB
C:\ORACLE\APP\RABRAGHIB
?#/log                                                                                                                                                                                                                                                          FALSE     FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE diagnostic base directory
                                                                                                                                                                                                                                                                3957361937          0

      5100 tracefile_identifier                                                                      2


                                                                                                                                                                                                                                                                TRUE      TRUE  FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE trace file custom identifier
                                                                                                                                                                                                                                                                 978134115          0

      5102 max_dump_file_size                                                                        2
unlimited
unlimited
unlimited                                                                                                                                                                                                                                                       TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Maximum size (in bytes) of dump file
                                                                                                                                                                                                                                                                1271961010          0

      5116 trace_enabled                                                                             1
TRUE
TRUE
TRUE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE enable in memory tracing
                                                                                                                                                                                                                                                                1583875908          0

      5132 cell_offloadgroup_name                                                                    2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE

       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
FALSE      FALSE FALSE FALSE Set the offload group name
                                                                                                                                                                                                                                                                2577808808          0

      5143 enable_pluggable_database                                                                 1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Enable Pluggable Database
                                                                                                                                                                                                                                                                 515850361          0

      5147 pdb_os_credential                                                                         2


                                                                                                                                                                                                                                                                TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE pluggable database OS credential to bind
                                                                                                                                                                                                                                                                1858916307          0

      5148 pdb_file_name_convert                                                                     2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE PDB file name convert patterns and strings for create cdb/pdb
                                                                                                                                                                                                                                                                2311016676          0

      5151 noncdb_compatible                                                                         1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Non-CDB Compatible
                                                                                                                                                                                                                                                                2594626030          0

      5154 common_user_prefix                                                                        2
C##
C##
NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     TRUE  FALSE
FALSE      FALSE FALSE FALSE Enforce restriction on a prefix of a Common User/Role/Profile name
                                                                                                                                                                                                                                                                1614452063          0

      5162 target_pdbs                                                                               3
0
0
1                                                                                                                                                                                                                                                               TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE Parameter is a hint to adjust certain attributes of the CDB
                                                                                                                                                                                                                                                                 256241361          0

      5163 max_pdbs                                                                                  3
254
254
4098                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  FALSE
FALSE      FALSE FALSE FALSE max number of pdbs allowed in CDB or Application ROOT
                                                                                                                                                                                                                                                                1010400604          0

      5170 cdb_cluster                                                                               1
FALSE
FALSE
FALSE                                                                                                                                                                                                                                                           TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE if TRUE startup in CDB Cluster mode
                                                                                                                                                                                                                                                                2200453584          0

      5171 cdb_cluster_name                                                                          2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE FALSE     FALSE FALSE
FALSE      FALSE FALSE FALSE CDB Cluster name
                                                                                                                                                                                                                                                                1639532350          0

      5174 standby_pdb_source_file_directory                                                         2


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE standby source file directory location
                                                                                                                                                                                                                                                                 990771014          0

      5175 standby_pdb_source_file_dblink                                                            2


                                                                                                                                                                                                                                                                TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE database link to standby source files
                                                                                                                                                                                                                                                                3758932138          0

      5180 remote_recovery_file_dest                                                                 2


NONE                                                                                                                                                                                                                                                            TRUE      FALSE IMMEDIATE TRUE  FALSE
FALSE      FALSE FALSE FALSE default remote database recovery file location for refresh/relocate
                                                                                                                                                                                                                                                                3589523542          0


       NUM NAME                                                                                   TYPE
---------- -------------------------------------------------------------------------------- ----------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DISPLAY_VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
DEFAULT_VALUE                                                                                                                                                                                                                                                   ISDEFAULT ISSES ISSYS_MOD ISPDB ISINS
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- --------- ----- --------- ----- -----
ISMODIFIED ISADJ ISDEP ISBAS DESCRIPTION
---------- ----- ----- ----- ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
UPDATE_COMMENT                                                                                                                                                                                                                                                        HASH     CON_ID
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- ---------- ----------
      5181 disable_pdb_feature                                                                       6
0
0
0                                                                                                                                                                                                                                                               TRUE      FALSE IMMEDIATE FALSE TRUE
FALSE      FALSE FALSE FALSE Disable features
                                                                                                                                                                                                                                                                2963331633          0

      5213 containers_parallel_degree                                                                3
65535
65535
65535                                                                                                                                                                                                                                                           TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Parallel degree for a CONTAINERS() query
                                                                                                                                                                                                                                                                  54876967          0

      5230 default_sharing                                                                           2
metadata
metadata
metadata                                                                                                                                                                                                                                                        TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE Default sharing clause
                                                                                                                                                                                                                                                                3481738328          0

      5259 pdb_lockdown                                                                              2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE pluggable database lockdown profile
                                                                                                                                                                                                                                                                2811081377          0

      5267 pdb_template                                                                              2


                                                                                                                                                                                                                                                                TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE PDB template
                                                                                                                                                                                                                                                                 477875923          0

      5281 shrd_dupl_table_refresh_rate                                                              3
60
60
60                                                                                                                                                                                                                                                              TRUE      FALSE IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE duplicated table refresh rate (in seconds)
                                                                                                                                                                                                                                                                1277469149          0

      5313 multishard_query_data_consistency                                                         2
strong
strong
strong                                                                                                                                                                                                                                                          TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE consistency setting for multishard queries
                                                                                                                                                                                                                                                                2534037010          0

      5314 multishard_query_partial_results                                                          2
not allowed
not allowed
not allowed                                                                                                                                                                                                                                                     TRUE      TRUE  IMMEDIATE TRUE  TRUE
FALSE      FALSE FALSE FALSE enable partial results for multishard queries
                                                                                                                                                                                                                                                                 161456481          0


443 rows selected.
```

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

```sh
SQL> SELECT name, value FROM v$parameter WHERE name IN ('sga_target', 'db_name');

NAME
--------------------------------------------------------------------------------
VALUE
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
sga_target
8959033344

db_name
DBA

```

```sh
SQL> ALTER SYSTEM SET sga_target = 8540M SCOPE=MEMORY; -- Current 8740M
  2  ;
ALTER SYSTEM SET sga_target = 8540M SCOPE=MEMORY; -- Current 8740M
                                                *
ERROR at line 1:
ORA-00922: missing or invalid option

```

```sh
SQL> ALTER SYSTEM SET sga_target = 8540M SCOPE=MEMORY
  2  ;

System altered.
```

```sh
SQL> SHOW PARAMETER sga_target;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
sga_target                           big integer 8544M
```

```sh
SQL> ALTER SYSTEM SET sga_target=8340M SCOPE=MEMORY
  2  ;

System altered.
```

```sh
SQL> SHOW PARAMETER sga_target;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
sga_target                           big integer 8352M
```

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

```sh
SQL> SHOW PARAMETER sga_target;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
sga_target                           big integer 8544M
```

```sh
SQL> ALTER SYSTEM SET sga_target=8340M SCOPE=SPFILE;

System altered.
```

```sh
SQL> SHOW PARAMETER sga_target;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
sga_target                           big integer 8544M
```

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

```sh
SQL> ALTER SYSTEM SET db_block_size = 4096 SCOPE=MEMORY;
ALTER SYSTEM SET db_block_size = 4096 SCOPE=MEMORY
                 *
ERROR at line 1:
ORA-02095: specified initialization parameter cannot be modified
```

```sh
SQL> SHOW PARAMETER spfile;

NAME                                 TYPE        VALUE
------------------------------------ ----------- ------------------------------
spfile                               string      C:\ORACLE\PRODUCT\19C\DBHOME_1
                                                 \DATABASE\SPFILEDBA.ORA
```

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

```sh
SQL> ALTER DATABASE BACKUP CONTROLFILE TO TRACE AS 'D:\GitHub\Study\S7\DBA\backup\atelier-04.sql';

Database altered.
```

```sh
SQL> cat D:\GitHub\Study\S7\DBA\backup\atelier-04.sql
SP2-0734: unknown command beginning "cat D:\Git..." - rest of line ignored.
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

```sh
SQL> spool off;
```
