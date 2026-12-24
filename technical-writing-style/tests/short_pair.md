# Short pair fixture

The migration finished at 02:10 UTC. The pager never fired. The on-call engineer found the dropped index at 09:30 when the morning report ran twice as long as usual, and she rebuilt it from the schema file in the repository (the one the migration tool had skipped because its name began with an underscore) before the second report started.
