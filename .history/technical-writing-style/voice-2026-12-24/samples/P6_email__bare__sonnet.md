Hi Priya,

I wanted to let you know that I'm moving the dashboard migration from Jan 16 to Jan 30.

On Jan 6 the upstream team changed the schema of the source table. They renamed two columns and dropped a third, and they haven't finalized the change. They say they need another week. I spent three days patching the pipeline to handle the renames, but the dropped column still breaks the regional spend view. I'd rather wait for the final schema than ship something that looks right but isn't.

Until the switch, your weekly funnel and regional spend reports will keep running on the old dashboard, so nothing changes for you in the meantime.

I'll send you a test link by Jan 23. That should give you time to check the numbers against what you expect before we cut over.

If Jan 30 causes a problem on your side, tell me and we can work out another date.

Thanks for your patience with this.

Best,
Andrew
