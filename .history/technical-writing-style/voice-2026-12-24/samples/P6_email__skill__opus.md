Hi,

I'd like to move the dashboard migration to the new BI tool from Jan 16 to Jan 30, and I need your agreement on the new date.

On Jan 6 the upstream team changed the schema of our source table: they renamed two columns and dropped one. They have not finalized the schema yet and say they need another week. I spent three days patching the pipeline to handle the renamed columns. The dropped column still breaks the regional spend view, and I can't fix that until the upstream team settles the schema.

Your weekly funnel and regional spend reports depend on this dashboard. Both will keep running on the old dashboard until Jan 30, so you won't see any change to them before then. I'll send you a test link by Jan 23 so you can check the numbers in the new tool before we switch.

Can you confirm that Jan 30 works for your team?

Thanks,
