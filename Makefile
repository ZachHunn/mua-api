SUPABASE_CLI=supabase

init:
	$(SUPABASE_CLI) init

start:
	$(SUPABASE_CLI) start

stop:
	$(SUPABASE_CLI) stop

db-reset:
	$(SUPABASE_CLI) db reset

status:
	$(SUPABASE_CLI) status
