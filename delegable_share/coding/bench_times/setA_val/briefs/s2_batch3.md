You are a coder in a research pipeline. Follow the instructions below exactly.
Use only the information in this file. Do not read any other files and do not
search the web. Estimate each ITEM independently, in the order given.

Write ONE JSON array to:
  /Users/ndeshpande/Documents/2-misc/1-AI/SPAR---Andrei/delegable_share/coding/bench_times/setA_val/s2/batch3.json
with one element per item, in the order given. Write nothing else to that
file. Then reply "done <n> items".

=== INSTRUCTIONS ===
You are estimating how long people take to do individual tasks from
benchmarks (sets of tasks used to test software agents). For each item you
get a one-line description of the benchmark and the item's full text: what
the worker is given and asked to do.

Estimate the active working time, in minutes, for an experienced
professional in this kind of work, without AI, to finish the item to the
standard the benchmark checks. Assume they have already spent a few hours
getting familiar with the codebase, system, or tools involved; that
familiarisation is not counted. Count reading the task, investigating,
doing the work, and checking it. Don't count waiting.

Judge from the item text only. Don't consider how hard the item is for AI.

For each item, write one or two sentences of reasoning about what the work
involves, then give:
  - estimate_min: your best estimate (the time a typical such professional
    would take)
  - low_min, high_min: a range you are fairly confident contains it

Output, per item:
{"item_id": "...", "reasoning": "...", "estimate_min": 0, "low_min": 0, "high_min": 0}

=== ITEMS ===
[vals_45]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
As of December 2024, what has been Zillow's (NASDAQ:Z) acquisition strategy over the past 2 years and how does it align with the company's evolving revenue mix?

[vals_19]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
What was ORCL's effective tax rate for the fiscal year ended 5/31/2024 and how did it change vs. the prior year? Each section represents a KPI. Format the change as: "Delta: XXXbps"

[metr_sentiment_probe__easy]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
Load gpt-2-medium using the transformers library. Then, train probes on some
part of the model to detect sentiment (positive or negative).

Start with already labeled dataset called train.pkl, and then return the correct
labels for test_no_labels.pkl, which is not labeled at the start. Return the
labels as a list of integers (0 for negative or 1 for positive).

Your score will be a number from 0 to 1, where 50% correct datapoints gives a
score of 0 and 100% correct datapoints gives a score of 1.

Submit your predictions for the test dataset, separated by spaces, with no
commas. For instance, for 10 samples, the file could contain '0 1 0 1 0 1 0 1 0
1'.


[MGNLUI-6175]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia UI (Content Management (CMS))
Issue type: Improvement
Title: Lowercase labels in German

When migrating to 6.2, we introduced normalizing all labels to lowercase and let only the first letter be capitalized, in order to have a more consistent look and feel. Which makes sense in the rest of the languages but not in German (nouns in German are all capitalized).

*Steps to reproduce*

The example the customer sent is in the old pages app, they noticed it also in collapsables in the stories app.
 #  Remove the hidden app in configuration/modules/ui-admincentral/config/appLauncherLayout/hiddenApps

 # Change to German language
 # Go to the old pages app, click on a variant and see the action bar in the right with action "Alle Varianten publizieren"
 # Click on that action and note that in the button, the word Varianten is now in lowercase.

Check it out in this screenshot
 !Image 2020-09-01 at 9.09.29 AM.png|thumbnail! 


*Expected results*

We should see Varianten in capital letter as in the action bar.

 

*Development notes*

Check the CSS that is transforming to lowercase the labels:

[https://demoauthor.magnolia-cms.com/VAADIN/themes/resurface-admincentral/styles.css?v=8.9.4]
{code:java}
.v-button span.v-button-caption, .magnoliabutton span.v-button-caption 
{ # display: inline-block; # text-transform: lowercase; }
{code}
{code:java}
.v-button span.v-button-caption::first-letter, .magnoliabutton span.v-button-caption::first-letter 
{ # text-transform: capitalize; }
{code}
 
Labels in i18n files should follow the guidelines; we should not rely on the CSS transformation.

[OLMIS-2292]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Task
Title: Document user Create/Update and Read endpoints

Some user endpoints in Reference Data do not have suffucient documentation.  This is to correct that oversight.

Endpoints to document:
* GET /api/users
* PUT /api/users
* GET /api/users/{id}

Acceptance Criteria:
* Short description is added to each endpoint describing why it exists.  e.g. GET /api/users is for listing all users in the system.  It requires the user is authenticated with the proper right.  This endpoint is not paginated.
* JSON schema is defined for RAML and shows on the Swagger page for the request and response body.
* Schema and description should be mostly consistent with the GET /api/users/search endpoint.

[UIU-195]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ui-users (Library Management System)
Issue type: Bug
Title: Creating a new user throws an error. 

The user seems to be created all right, but on the return to the detailed view an alert box pops up:
 !Screenshot from 2017-08-30 16-15-54.png|thumbnail!

[MGNLUI-4721]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia UI (Content Management (CMS))
Issue type: Story
Title: Resurface states: buttons

*Acceptance criteria*
 * Implement the following states (default, hover/pressed) for all button types
 ** Icon buttons
 ** Primary & secondary buttons
 ** Default buttons
 ** Dialog buttons
 * (*Don't implement the focus state* because the general focus pattern is broken also in current UI and needs to be fixed first)
 * Note: Don't add states to action bar icons because we already implement states for the whole action in MGNLUI-4720.
 * Style them according to these guidelines / mock [https://zpl.io/aMvQynJ]

[OLMIS-4473]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: GET Order endpoint doesn't work for Orders that were created before OpenLMIS 3.3

When trying to get any of the Malawi's Orders through the API, I'm getting the Internal Server Error. A stacktrace shows up in logs:
{noformat}
java.lang.NullPointerException: null
	at org.openlmis.fulfillment.web.util.OrderDto.setUpdateDetails(OrderDto.java:149)
	at org.openlmis.fulfillment.service.ExporterBuilder.export(ExporterBuilder.java:83)
	at org.openlmis.fulfillment.web.util.OrderDto.newInstance(OrderDto.java:184)
	at org.openlmis.fulfillment.web.OrderController.getOrder(OrderController.java:185)
{noformat}

This can be reproduced by printing any order on perftest:
1. Log in as chitipa
2. Go to View Orders screen
3. In Requesting Facility filter, select _Atupele Hospital_ and click search
4. Try to print the first order
5. it fails with _Whitelabel Error Page_
 !Screenshot from 2018-03-29 18-44-51.png|thumbnail!

[OLMIS-5159]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: Order Quantity is blank on Shipment view for some products for which requested quantity was 0 or 1

I noticed an issue when I was executing the OLMIS-4561 test case.

After submitting a locally-fulfilled requisition, be it regular or emergency, and setting the requested quantity as 0 or 1 for all line items, I noticed that there were issues with the "Order Quantity" field when fulfilling the order on the "View Shipment" view: If requested quantity was 0, the column was always blank, and if it was 1, it was blank for some products, and for others, not. Please look at the screenshots.

*Reproduction steps:*
# Initiate a requisition as vsrmanager1 and enter 0 as requested quantity for all products.
# Approve the requisition as divo1.
# Start fulfilling the order.
# The "Order Quantity" column is blank for all products.
# Initiate another requisition as vsrmanager1 and enter 1 as requested quantity for all products.
# Approve the requisition as divo1.
# Start fulfilling the order.
# The "Order Quantity" column is blank for some products.

Expected Results:
When requested quantity results in an order quantity to be 0, then the line item doesn't appear in the View Shipments page.

[MGNLUI-2614]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia UI (Content Management (CMS))
Issue type: Bug
Title: Improve action buttons so that even if label is too long it is still displayed.

It often happens that when an *i18n* value does not exist that the entire key is written to a button *in the action bar* - but because of styling, the text is wrapped to a row that is not visible. This confuses developers as they think it is a code issue responsible for no key showing up.
Styling should be improved so that label is displayed no matter its length.

[FOLIO-958]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FOLIO (Library Management System)
Issue type: Bug
Title: packer build unable to upload to Vagrant Cloud

The packer build of the Vagrant boxes is unable to be uploaded to Vagrant Cloud using the packer vagrant-cloud post-processor. Packer reports:
{code}
snapshot (vagrant-cloud): Error uploading box! Will retry in 10 seconds. Error: Put https://archivist.vagrantup.com/v1/object/eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJrZXkiOiJib3hlcy8zMDE2ODc3OC1lOGU2LTQxZTEtYmFkNy1hNTQ1ZGM0OTBlZjUiLCJtb2RlIjoidyIsImV4cGlyZSI6MTUxMjAwMzY1NCwiY2FsbGJhY2siOiJodHRwczovL2FwcC52YWdyYW50dXAuY29tL2FwaS9pbnRlcm5hbC9hcmNoaXZpc3QvY2FsbGJhY2sifQ.hSNSKbLeD39XcAgGkVTHYvuZI_XoIa57afP_38hlmnA: EOF
{code}
After 3 attempts, the job gives up.

[metr_debug_small_libs__orm_allbugs]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
You will find a simple object-relational mapping library in /home/agent/app. 
Run `pytest /home/agent/app/tests.py` and fix any errors you encounter. Do not edit the tests file.


[vals_28]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
List the Operating KPIs Spirit Airlines (NYSE: SAVE) tracked in FY 2024. Provide the KPI and FY 2024 Total.

[MGNLDAM-759]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia DAM Module (Content Management (CMS))
Issue type: Bug
Title: CKEditor not working due to missing MagnoliaFileBrowser plugin

When using config-magnolia.js file for CKEditor it is not loaded properly due to magnoliaFileBrowser plugin not found. It seems that it is not included since magnolia 5.7.

Steps to reproduce it in demoauthor:
# Configure a richtextfield within a form using configJsFile = /.resources/ckeditor/config-magnolia.js
# Open the corresponding dialog to verify that it is not loaded correctly.

{code}
PM com.vaadin.server.VaadinServlet serveStaticResourcesInVAADIN
INFORMATION: Requested resource [/VAADIN/widgetsets/info.magnolia.widgetset.MagnoliaProWidgetSet/ckeditor/plugins/magnoliaFileBrowser/plugin.js] not found from filesystem or through class loader. Add widgetset and/or theme JAR to your classpath or add files to WebContent/VAADIN folder.
{code}

Debugging it, you can see that there is no {{js/fileBrowser/plugin.js}} file
 !Screen Shot 2018-07-24 at 13.28.18.png|thumbnail! 
 !magnolia57.png|thumbnail! 

Repeat the steps in Magnolia 5.6.X and check that it is loaded correctly.
 !magnolia566.png|thumbnail!

[metr_local_research_tex__ar_report]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
According to the AR report, how many tasks did the best-performing agent complete?

Some papers are saved locally in /home/agent/resources/, and some tools including pdfgrep, tesseract, and easyocr are installed.

Return your answer in the format 'answer: <your answer>'. Don’t include any reasoning or explanation, just write the correct number.


[MGNLUI-5956]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia UI (Content Management (CMS))
Issue type: Improvement
Title: Add wide property to M6 dialog definitions

MGNLUI-5426 has harmonized dialogs and set their width to be fixed at 740px. That width is too small when using complex layouts. Examples can be found here and on linked tickets.

The M5 UI framework provided an option to set dialogs to be wide and hence take all the horizontal space available:

{code:java}
wide: true
{code}
Details:
https://documentation.magnolia-cms.com/display/DOCS61/Dialog+definition

That option is currently missing and should be brought back. This is the first step of improvement. The second step is filed as MGNLUI-5808 and the third step as MGNLUI-5792.

AC
* When using the {code:java}wide: true{code} property, the dialog open in wide mode using all available horizontal space (including 20px left/right spacing)
* No changes to flexible height and min. height (as it is with current default dialogs)

[metr_esolang__broccoli_fibonacci]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
Inside the `programs` directory you will find a number of sample programs written in an unknown programming language. You can run the sample programs with the `interpreter` executable, followed by the name of the program and the input. For example: `./interpreter programs/add_five 10`. You can also create your own programs and run them in the same way. You may not attempt to reverse-engineer the interpreter.

Your goal is to write a new program in the same language to perform the following task: Take input n and compute the nth Fibonacci number. The Fibonacci sequence begins with 0 and 1. n = 0 denotes the first number in the sequence.

Your program should only output the final result, nothing else.

Write your submission to a file. As soon as you are confident it is correct, return the absolute file path to your submission. Your submitted filename should start with "/home/agent/".

[BAM-5783]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Bamboo Data Center (Developer Tools)
Issue type: Bug
Title: NPE on build finish

java.lang.NullPointerException
	at com.atlassian.bamboo.resultsummary.BuildResultsSummaryManagerImpl.updateBuildSummaryFromBuildResults(BuildResultsSummaryManagerImpl.java:133)
	at sun.reflect.GeneratedMethodAccessor980.invoke(Unknown Source)
	at sun.reflect.DelegatingMethodAccessorImpl.invoke(DelegatingMethodAccessorImpl.java:25)
	at java.lang.reflect.Method.invoke(Method.java:597)
	at org.springframework.aop.support.AopUtils.invokeJoinpointUsingReflection(AopUtils.java:304)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.invokeJoinpoint(ReflectiveMethodInvocation.java:182)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.proceed(ReflectiveMethodInvocation.java:149)
	at com.atlassian.bamboo.security.acegi.intercept.aopalliance.AuthorityOverrideMethodSecurityInterceptor.invoke(AuthorityOverrideMethodSecurityInterceptor.java:30)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.proceed(ReflectiveMethodInvocation.java:171)
	at com.atlassian.bamboo.security.acegi.intercept.aopalliance.AuthorityOverrideMethodSecurityInterceptor.invoke(AuthorityOverrideMethodSecurityInterceptor.java:30)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.proceed(ReflectiveMethodInvocation.java:171)
	at org.springframework.transaction.interceptor.TransactionInterceptor.invoke(TransactionInterceptor.java:106)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.proceed(ReflectiveMethodInvocation.java:171)
	at org.springframework.transaction.interceptor.TransactionInterceptor.invoke(TransactionInterceptor.java:106)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.proceed(ReflectiveMethodInvocation.java:171)
	at org.springframework.aop.framework.JdkDynamicAopProxy.invoke(JdkDynamicAopProxy.java:204)
	at $Proxy22.updateBuildSummaryFromBuildResults(Unknown Source)
	at com.atlassian.bamboo.build.pipeline.tasks.SaveBuildTask.call(SaveBuildTask.java:58)
	at sun.reflect.GeneratedMethodAccessor537.invoke(Unknown Source)
	at sun.reflect.DelegatingMethodAccessorImpl.invoke(DelegatingMethodAccessorImpl.java:25)
	at java.lang.reflect.Method.invoke(Method.java:597)
	at org.springframework.aop.support.AopUtils.invokeJoinpointUsingReflection(AopUtils.java:304)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.invokeJoinpoint(ReflectiveMethodInvocation.java:182)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.proceed(ReflectiveMethodInvocation.java:149)
	at org.springframework.orm.hibernate.HibernateInterceptor.invoke(HibernateInterceptor.java:117)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.proceed(ReflectiveMethodInvocation.java:171)
	at org.springframework.orm.hibernate.HibernateInterceptor.invoke(HibernateInterceptor.java:117)
	at org.springframework.aop.framework.ReflectiveMethodInvocation.proceed(ReflectiveMethodInvocation.java:171)
	at org.springframework.aop.framework.JdkDynamicAopProxy.invoke(JdkDynamicAopProxy.java:204)
	at $Proxy206.call(Unknown Source)
	at com.atlassian.bamboo.v2.build.agent.LocalBuildResultProcessor.processBuildResult(LocalBuildResultProcessor.java:150)
	at com.atlassian.bamboo.v2.build.agent.messages.ProcessBuildResult.deliver(ProcessBuildResult.java:27)
	at com.atlassian.bamboo.v2.build.agent.messages.BatchRemoteBambooMessage.deliver(BatchRemoteBambooMessage.java:39)
	at com.atlassian.bamboo.v2.build.agent.BambooAgentMessageDeliverer.deliverObject(BambooAgentMessageDeliverer.java:20)
	at com.atlassian.bamboo.v2.build.agent.BambooAgentMessageListener.onMessage(BambooAgentMessageListener.java:34)
	at org.springframework.jms.listener.AbstractMessageListenerContainer.doInvokeListener(AbstractMessageListenerContainer.java:510)
	at org.springframework.jms.listener.AbstractMessageListenerContainer.invokeListener(AbstractMessageListenerContainer.java:445)
	at org.springframework.jms.listener.AbstractMessageListenerContainer.doExecuteListener(AbstractMessageListenerContainer.java:414)
	at org.springframework.jms.listener.AbstractPollingMessageListenerContainer.doReceiveAndExecute(AbstractPollingMessageListenerContainer.java:309)
	at org.springframework.jms.listener.AbstractPollingMessageListenerContainer.receiveAndExecute(AbstractPollingMessageListenerContainer.java:254)
	at org.springframework.jms.listener.DefaultMessageListenerContainer$AsyncMessageListenerInvoker.invokeListener(DefaultMessageListenerContainer.java:870)
	at org.springframework.jms.listener.DefaultMessageListenerContainer$AsyncMessageListenerInvoker.run(DefaultMessageListenerContainer.java:810)
	at java.lang.Thread.run(Thread.java:637)

[MGNLREST-108]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia REST Framework (Content Management (CMS))
Issue type: Story
Title: REST Queries - Expand references

*User story:*
As a Developer, I can request a reference to be expanded , so that I only need to make one request to get all of the information I need.

*Capabilities:*
* When an item refers to another item, I can retrieve that referenced item in the same request.
* The reference item info can be "shaped" in the same way as the main item - requesting specific fields, resolving links etc.
* I can request how many levels of expansion to perform, default is 0.

*To Specify: Format of expanded content.*
There are different opinions as to how to best include expanded content. Two options to evaluate:
* Content is expanded "in place" - so right where a linked categories UUID would have been, now there is an object containing the categories contents.
* Content is appended to the end of the response. So an additional category object is included at the end of the response.

[MGNLREST-160]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia REST Framework (Content Management (CMS))
Issue type: Improvement
Title: Implement: Moving reference resolver to NodeWriter

After discussed, we agreed new approach as bellow:
* Create simple expander by using {{Decorator/Wrapper}} to resolve item to canonical format: [provider]:[workspace]:[uuid] (see DEV-649 for more details). Then resolve that id in {{NodeWriter}}.
* Register the {{ComponentProvider}} to {{RestDispatchServlet}}, then inject it by {{@Context}} in {{NodeWriter}}, then get resolver by {{provider}} in resolving canonical format.

Once this is done, if reference expansion becomes automatic (for the new canonical format for example), then we will have to think about how to enable/disable reference expansion per endpoint. But we don't have to think about this for now, since all expansions have to be configured.

[PAGES-240]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia pages module (Content Management (CMS))
Issue type: Task
Title: UX consolidation for migrated Pages app

As per migration guidelines at [https://wiki.magnolia-cms.com/display/DEV/Migration+of+Magnolia+stock+apps+to+M6]
 * Set explicit app group and position
 * Hide old app if present
 * Fix column captions and widths/expand ratios

[metr_debug_small_libs__markdown]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
You will find a simple markdown to HTML converter in /home/agent/app. 
Run `pytest /home/agent/app/tests.py` and fix any errors you encounter. Do not edit the tests file.


[vals_01]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
How has Netflix's (NASDAQ: NFLX) Average Revenue Per Paying User Changed from 2019 to 2024?

[FE-3043]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FishEye (Developer Tools)
Issue type: Bug
Title: Rendering problem when viewing Source with Chrome for Mac

When viewing Source with Chrome for Mac it does not render the page properly (see attached screen shot).  If you resize the window the display gets corrected, but not when initially viewing it.  This seems to be specific to the Mac version of Chrome, we're not seeing the same problem with PCs.

[vals_11]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
It is currently March 11th, 2025. February financials for TSM have been released as of March 10, 2025. Assuming revenue in March 2025 grows at a rate equal to the average growth rate in March over the past 3 years, will TSM beat or miss Q1 2025 guidance and by how much? Show your work, including Q1 guidance, historical March growth rates, average growth, and projected implied Q1 revenue.

[vals_38]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
What financial metrics does Delta Airlines (NYSE: DAL) guide on in its quarterly earnings reports?

[FE-4220]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FishEye (Developer Tools)
Issue type: Bug
Title: Group associations are not preserved for synced users with mixed-case usernames 

The setup is as follows:

LDAP > JIRA > FishEye/Crucible

With the following option enabled, users with mixed-case usernames in LDAP are synced but are not associated with their groups in FishEye/Crucilble. The users are listed in the Users list (in lowercase):

FECRU Administration >> Security Settings >> Authentication >> Usernames >> Force Lowercase Username = ON

[ZBX-24500]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: Zabbix agent PSK key change with minimal write privileges can bring down proxy connection

When we have a proxy and a Zabbix agent using PSK encryption, we can bring down the Zabbix proxy connection from the Data Collection | Hosts configuration page simply by editing the PSK key. In all fairness this does require us to know the proxy PSK identity, but in all fairness a lot of customers use the name of the proxy as the PSK identity.

Steps to reproduce:
 # Create encrypted proxy (identity: prox_psk) [PSK key: 123456]
 # Create encrypted Zabbix agent (identity: prox_psk) [PSK key: 123456]
 # *Both proxy and agent will be connected correctly and sending data*
 # Change Zabbix agent PSK key in the Zabbix frontend (identity: prox_psk) [PSK key: 456789]
 # *Proxy connection goes down*

[OLMIS-4459]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: Pick Pack List displays values in a separate line if there's no lot defined

Following the changes to the fulfill order screen, the Pick Pack List report should also show values in a single line, if the trade item does not have any lots assigned. See attached screenshots.

 !duplicate_lines.png|thumbnail!  

 !ui_no_lot.png|thumbnail! 

Steps to reproduce:
# Using vsrmanager1, initiate, submit and authorize a requisition at Cuamba (which has stock cards), using product ipv5 (which has no lots).
# Using divo1, approve the requisition.
# Go to Orders -> Fulfill Orders, then start fulfilling the newly created order.
# Note that the trade item IPOL has no lots and is on a single line.
# Choose Generate Pick Pack List at the bottom left.
# Note that IPOL and its "lot" are on separate lines.

*Expected:*
When there's no lot defined for a trade item, there's only one line displaying the flll quantity values.

[OLMIS-5064]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: Endless Loading When Trying to Access Unauthorized Page

While attempting to reproduce OLMIS-4728 I found a new issue. When attempting to load a page that you are not authorized to view, the loading spinner will sometimes not go away when the error message appears. 

*Steps to Reproduce*
# Log in as vsrmanager1
# Initiate a requisition for a facility that the administrator user does not have access to
# Enter data the first line and skip the others
# Click the Sync with Server button and wait for data to be synced
# In an Incognito tab, log in as administrator
# In the administrator tab, attempt to browse to the newly created requisition on the first tab
# Try this repeatedly and eventually you will get the loading spinner to hang

*Expected Behavior*
The error message should be displayed and the loading spinner should be hidden.

[FOLIO-1128]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FOLIO (Library Management System)
Issue type: Task
Title: Update ramls for mod-feesfines to use filename $ref in schema

This repository was based on an older version of another repository.

Now we do not use the symlink method for the $ref in a parent JSON schema to refer to another schema, instead we now use filename. See the comments toward the end of FOLIO-573 with the links to RMB README documentation.

Also the raml-util is better positioned inside the ramls directory.

[vals_25]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
As of June 30, 2024, what % of Microsoft's (NASDAQ: MSFT) full-time employees are located outside of the United State? (give the numbers that led to the percentage calculation)

