Hi,

I'd like to move the dashboard migration to the new BI tool from Jan 16 to Jan 30, a two-week delay.

On Jan 6 the upstream team changed the schema of the source table: they renamed two columns and dropped one. They have not finalized the change and say they need another week. I spent three days patching the pipeline to handle the renames, but the dropped column still breaks the regional spend view, so I can't migrate that view until the schema is final.

Until Jan 30, your two dependent reports, the weekly funnel and regional spend, keep working on the old dashboard.

I will send you a test link by Jan 23 so you can check the numbers before the switch.
