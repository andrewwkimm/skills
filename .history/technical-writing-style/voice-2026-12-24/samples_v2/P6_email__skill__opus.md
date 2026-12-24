Hi,

I'd like to move the dashboard migration to the new BI tool from Jan 16 to Jan 30. Your weekly funnel and regional spend reports will keep working on the old dashboard until then, so neither one breaks in the meantime.

On Jan 6 the upstream team changed the schema of the source table. They renamed two columns and dropped a third, and they've told us they need another week to finalize it. I spent three days patching the pipeline to handle the renames, but the dropped column still breaks the regional spend view. I'd rather wait for the final schema than move your reports onto one that could change again in a week.

I'll send you a test link by Jan 23 so you can check the numbers before we switch. Does Jan 30 work for you?

Thanks,
