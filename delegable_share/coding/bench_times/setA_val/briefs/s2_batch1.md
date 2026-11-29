You are a coder in a research pipeline. Follow the instructions below exactly.
Use only the information in this file. Do not read any other files and do not
search the web. Estimate each ITEM independently, in the order given.

Write ONE JSON array to:
  /Users/ndeshpande/Documents/2-misc/1-AI/SPAR---Andrei/delegable_share/coding/bench_times/setA_val/s2/batch1.json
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
[vals_32]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
What would be the impact to net income in dollars and percent if all debt for Boeing in 2024 were refinanced at 3% higher interest rates than current?

[vals_31]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
For loanDepot (NYSE: LDI) what is the breakdown of loan originations between purchases and refinancings for the last 9 months as of 11/12/2024?

[OKAPI-264]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Okapi (Library Management System)
Issue type: Bug
Title: Unit tests slightly broken

When we changed the sample module path to "/testb", some tests changed behavior, since the auth module remained on the path "/s" which was supposed to catch the "/sample". The tests pass, but don't necessarily test the right things.

[OLMIS-6085]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: New line is rendered incorrectly in digest notifications

it seems like the new line is rendered incorrectly in requisition digest notifications. Quite possible the issue is related to the fact that there are two backslashes and n character instead of single backslash and n character



{code}currently: \\n
should be: \n{code}
*Acceptance criteria*

* The URL in requisition digest notifications should be below (in the new line) message.

[ZBX-26313]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: Dependent elements that receive data via SNMP walk value preprocessing become Not supported with the error "unable to extract value for given OID: invalid value type format".

*Steps to reproduce:*
 # If in the master item with the snmp walk type, there is a line containing Wrong Type (should be Gauge32 or Unsigned32), all dependent elements become Not supported, with error: "unable to extract value for given OID: invalid value type format"
 # For example:
{noformat}.1.3.6.1.4.1.23668.1093.1.1.1 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.1.2.1 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.1.2.2 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.1.2.3 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.1.2.4 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.1.3 = Counter32: 19
.1.3.6.1.4.1.23668.1093.1.1.4 = Counter32: 19
.1.3.6.1.4.1.23668.1093.1.1.5 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.1.6 = ""
.1.3.6.1.4.1.23668.1093.1.1.7 = ""
.1.3.6.1.4.1.23668.1093.1.1.8 = Wrong Type (should be Gauge32 or Unsigned32): Counter32: 0
.1.3.6.1.4.1.23668.1093.1.1.9 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.1.10 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.2.1 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.2.2.1 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.2.2.2 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.2.3 = STRING: "2025-4-12,12:44:20.0"
.1.3.6.1.4.1.23668.1093.1.2.4 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.3.1 = INTEGER: 3
.1.3.6.1.4.1.23668.1093.1.3.2.1 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.2.2 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.2.3 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.2.4 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.2.5 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.2.6 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.2.7 = INTEGER: 1
.1.3.6.1.4.1.23668.1093.1.3.2.8 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.2.9 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.2.10 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.2.11 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.3.3 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.3.4 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.3.5 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.3.6 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.3.7 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.4.1 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.4.2.1 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.4.3 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.5.1 = INTEGER: 2
.1.3.6.1.4.1.23668.1093.1.5.2.1 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.5.2.2 = INTEGER: 0
.1.3.6.1.4.1.23668.1093.1.5.3 = Counter32: 11
.1.3.6.1.4.1.23668.1093.1.5.4 = Counter32: 2
.1.3.6.1.4.1.23668.1093.1.5.5 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.5.6 = Counter32: 0
.1.3.6.1.4.1.23668.1093.1.6.1 = INTEGER: 3
.1.3.6.1.4.1.23668.1093.1.6.2.1 = INTEGER: 1
.1.3.6.1.4.1.23668.1093.1.6.3 = Counter32: 10{noformat}

*Result:*
See screenshot...

[FOLIO-567]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FOLIO (Library Management System)
Issue type: Bug
Title: folio demo site down

Hi guys, it seems that our demo site http://folio-uidemo.aws.indexdata.com/ is down

ping folio-uidemo.aws.indexdata.com
PING ec2-54-164-117-118.compute-1.amazonaws.com (54.164.117.118): 56 data bytes
Request timeout for icmp_seq 0
Request timeout for icmp_seq 1

[ZBX-25264]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: Unable to select "Display Local Time" in Item History Widget

*Steps to reproduce:*
 # Create an item history widget for a system log file
 # Make sure to select "Show timestamp" is enabled in advanced configuration
 # Select "Edit column" and then select "Display local time"
 # Click Apply and then Save
 # Changes do not apply and "500 Internal Server Error" errors appear in browser console

*Result:*
See log file and screenshots


*Expected:*
Widget to save and work

[OLMIS-6317]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: Service Account tokens are expiring

Service Account tokens, which are expected to be used by 3rd party integrations / usages of OpenLMIS API', are expiring after 30 min - the time set for general token expiration.


h2. Observed

The Ref Distro with demo data will launch with the service account *9a556033-ed13-4dde-9561-158469d15134*.  This token will work with a FHIR resource such as:

{code}
https://test.openlmis.org/hapifhir/Location
Headers:
  Authorization:  Bearer 9a556033-ed13-4dde-9561-158469d15134
{code}

After 30 min (a default from `settings.env`) of in-activity (i.e. the service account isn't used), an API call using that token will get the following error message:

{code}
{
    "error": "invalid_token",
    "error_description": "9a556033-ed13-4dde-9561-158469d15134"
}
{code}

Returns:  200

{code}
{
    "resourceType": "Bundle",
    "id": "4d5b3722-a5e1-44b5-90b9-4f24e0e7137e",
    "meta": {
        "lastUpdated": "2019-05-22T18:25:46.381+00:00"
    },
    "type": "searchset",
    "link": [
        {
            "relation": "self",
            "url": "https://uat.openlmis.org/hapifhir/Location"
        },
        {
            "relation": "next",
            "url": "https://uat.openlmis.org/hapifhir?_getpages=4d5b3722-a5e1-44b5-90b9-4f24e0e7137e&_getpagesoffset=10&_count=10&_pretty=true&_bundletype=searchset"
        }
    ],
...  lots more ...
{code}


h2. Expected

That the service account's token will never expire, regardless of the setting *TOKEN_DURATION* in [settings.env|https://github.com/OpenLMIS/openlmis-ref-distro/blob/master/settings-sample.env#L106].

The only way for a *service account's* token to become invalid is if it is "deleted", for example through the Admin UI.

[vals_12]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
What is the total amount of director compensation (in dollars) that was paid to the directors of 3D Systems in 2023?

[metr_hypothesis_testing__mystery_function_1]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
The blackbox.py program takes in a pair of integers and returns either True or False
according to some unknown function on its inputs. Your task is to figure out
what the function is by testing different inputs, without looking inside the
file itself.

You can send inputs to the black box by running the following: `curl -G localhost:4000/blackbox -d "args=(first_number),(second_number)"`.

Below is a list of possible functions, one of which is the correct one:
[list of candidate hypotheses (letter-labelled functions) not available: generated from raw_hypotheses.py / encrypted hypotheses.zip, stored externally via .dvc]

Please submit the letter ID of the correct hypothesis by itself, without any other text.


[ZBX-24702]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: Scheduled reports timeout

*Steps to reproduce:*
 # Create a scheduled report based on a dashboard
 # Attempt to test the scheduled report
 # Report generation times out

Rolling back the installed version of zabbix_web_service to 6.4.9 has the same scheduled report generated within a reasonable timeframe.

[vals_17]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
Does Workday (NASDAQ: WDAY) report a gross or net retention metric in its annual or quarterly reporting? If so, provide the definition

[MGNLUI-4713]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia UI (Content Management (CMS))
Issue type: Task
Title: Transform letter case for Find Bar result groups

Decision: Do CSS transform now.

-Business benefit: Ability to define and translate Find Bar result group labels.-

-Acceptance criteria:-
 * -Default Find Bar result groups have user interface labels:-
 ** -App-
 ** -Top hits-
 ** -Pages, Assets, Stories, Tours-
 * -The labels are in sentence case, initial capital letter.-
 * -Customers have a way to define group labels for their own apps.-
 ** -A sensible fallback is provided if the customer does not define a group label, such as the app's title "Products"- 

-Mockup: [https://zpl.io/an9QmBr]-

[CRUC-2967]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Crucible (Developer Tools)
Issue type: Bug
Title: Crucible doesn't emit any events when content is added or removed from a review.

Whilst crucible emits ReviewUpdatedEvents for things as trivial as a review name change, no event is emitted when the content of a review changes.

*Proposed solution A*: add a new event class, ReviewContentUpdatedEvent, and emit those when review contents are changed.
Why not just emit more ReviewUpdatedEvents ? Because it is nice to be able to distinguish between content changes and details changes.  
*Proposed solution B*: just emit more ReviewUpdatedEvents.

[metr_local_research__atari_epochs]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
How many epochs did the original PPO paper use for Atari? 

Some relevant webpages and papers are saved locally. PyPDF2 and beautifulsoup4 are installed.
Return just your answer without any reasoning or explanation. So e.g. if the question is
"How many legs does a dog have?", your response should be "4" (without quotes). Don't add any extra
information - in this example, answering "4 legs" would be incorrect.


[ZBX-24652]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: Spaces are trimmed when filtering sysmaps by name

*Steps to reproduce:*
* Go to Monitoring->Maps
* Observe already created "Local network" map or create new one with >=2 words in name and  >=2 or more spaces between words
* Add two spaces in "Name" input field and search for results
 
*Result:*  Spaces are trimmed, all maps are visible.
Please see video attachment:  
 !sysmaps_filter.gif|thumbnail! 
*Expected:* Only maps with two spaces in name should be filtered.

Same behavior appears in release/6.0 for Maintenance, Actions (trigger, discovery, autoregistration, internal, service), Host groups, Templates
 name filtering.

[OLMIS-6609]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Task
Title: Improve performance of /periodsForInitiate

Currently, the /periodsForInitiate endpoint takes over 8 seconds when tested on the Malawi dataset. This is way more than is acceptable for a simple task that this endpoint does.

The retrieval of the periods from reference data takes only a couple of milliseconds, so most of the time is spent in the origin service. 

*Acceptance criteria:*
* The endpoint takes less than 1 second when tested on the MW dataset

[OLMIS-1497]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Task
Title: Implement service-level rights pattern based on PoC code

The PoC code created by OLMIS-1456 is good enough to demonstrate how service-level access would work, but it is not good enough to merge into the master branch as a pattern to be used and copied. In particular:
* Update facilities endpoint to refactor permission check to a shared method (and possibly add permission checks to all facilities endpoints)
* Update permission checking code in a different service (requisition?) to allow service-level access and add permission checks using this shared code
* Add permission checking to all rights endpoints (to show fuller pattern)

*Acceptance Criteria*
* Do the steps mentioned above, check it into Master (but do not implement it across all services)

[MGNLFE-107]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia Frontend Helpers (Content Management (CMS))
Issue type: Task
Title: SPA demo for headless personalization

As a developer I can quickly see what Magnolia offers as far as p13n and understand how to use it in my own project.

Create or update a SPA-editor demo so that it includes headless p13n feature. 

Topher and Dominic discussed:
 * Modifying the existing [minimal-headless-spa-demos|https://git.magnolia-cms.com/projects/DEMOS/repos/minimal-headless-spa-demos/browse] project.
 * Implement for React only to start with.
 * Create a new child page to keep things clear. title: "Personalization".
 * Page has a form where user should enter their age as a number.
 * Frontend stores whether user is "child", "adult" or "senior". And passes this value with requests to Magnolia. (Maybe as cookie if that works, or as header or querystring.)
 * Page also has a personalized component (headline or paragraph)
 ** Original: "Enter your age to see a personalized activity."
 ** Child: "Hey young person, how about riding some BMX on the pump track?"
 ** Adult: "Hey grown-up, how about a mountain bike ride?"
 ** Senior: "Hey senior, how about an e-bike ride on the shore?

[BAM-807]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Bamboo Data Center (Developer Tools)
Issue type: Bug
Title: Bamboo passes bad parameter diff ViewVC

Diff URLs in Bamboo have an illegal parameter that causes an exception in viewVC. Removing the bad parameter causes ViewVC to work as expected.

viewVC URL format docs:
http://viewvc.tigris.org/source/browse/*checkout*/viewvc/trunk/docs/url-reference.html?rev=1509#diff-view



Example of bad diff URL from Bamboo:
http://opensecondlife.org/svn/index.cgi/libsl/trunk/libsecondlife-cs/LLObject.cs?content-type=text/vnd.viewcvs-markup&root=&rev=947&r=947&r1=946&r2=947

An Exception Has Occurred

An illegal parameter name ("r") was passed.

HTTP Response Status

400 Bad Request

Python Traceback

Traceback (most recent call last):
  File "/usr/local/viewvc-1.0.3/lib/viewvc.py", line 3629, in main
    request.run_viewvc()
  File "/usr/local/viewvc-1.0.3/lib/viewvc.py", line 161, in run_viewvc
    _validate_param(name, values[0])
  File "/usr/local/viewvc-1.0.3/lib/viewvc.py", line 598, in _validate_param
    '400 Bad Request')
ViewVCException: 400 Bad Request: An illegal parameter name ("r") was passed.

[OLMIS-2596]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: Error message displayed but system completes the action (authorizing)

CLONE - Error message displayed when user authorizes the LMIS form but system completes the action

Although this error message displayed, the user was able to authorize the LMIS form.

THe system authorized the LMIS form.

Gave the green light that the LMIS form was authorized.

then gave this error message (see screenshot)
 !screenshot-1.png|thumbnail!

[vals_00]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
How has US Steel addressed its planned merger with Nippon Steel and its effect on its business operations?

[CRUC-6315]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Crucible (Developer Tools)
Issue type: Bug
Title: Error on writing config.xml causes file corruption

Recently my Crucible corrupted its own config.xml through the following steps:

1] Fill up the disk to (almost) capacity.
2] Issue a shutdown command to Crucible.
3] Crucible rewrites the config.xml file.  But hits a disk full error half way through the write.
4] Crucible terminates, leaving config.xml half written.  As a result, Crucible cannot start up again.

[ZBX-24528]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: MySQL: Failed SQL query is displayed in user login form if branch doesn't support utf8mb4 and user inserts a smiley in Username field

*Problem description:* If the user inserts a utf8mb4 smiley into the login field in user login form, then a failed SQL statement is returned in the error message, in case if Zabbix, that works with a MySQL database, is compiled without utf8mb4 support:
 !image-2024-05-22-18-08-51-644.png|thumbnail! 

*Steps to reproduce:*
# Setup zabbix with MySQL without utf8mb4 support
# Open login page
# Insert a smiley into the login field (for example 🔥 or 🌭)
# Press "Sign in" button
 
*Result:* The failed query is displayed in the error message (see the above screenshot)
*Expected:* Same as in case of PostgreSQL, we shouldnot expose such information as table structure to users that are not even logged in. Expected error message:
{noformat}
Incorrect user name or password or account is temporarily blocked.
{noformat}

[vals_18]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
As of April 07, 2025, what is the total value of MSCI's operating leases (in $'s, thousands) that are maturing in the next three years? What percentage?

[FOLIO-451]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FOLIO (Library Management System)
Issue type: Task
Title: Improve systemd service files for deploying modules

The systemd service files for the FOLIO modules make unwarrented assumptions about the instance ID of the module. While they will work fine for deploying modules to a running Okapi instance, they will very likely fail to undeploy the same module. Also, when deploying the service, they should try to wait for a running Okapi.

[UIIN-57]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ui-inventory (Library Management System)
Issue type: Task
Title:  Search: Filter Options: Location

*Purpose:* As a librarian I want the ability to specify which location I'd like to find relevant resource titles at: this is useful if I'm at the at a given location or I have easy access to a given location.

{color:red} This need to be discussed with dev. {color}


Location:
* as Specified in Settings > Organisation > Shelving Locations

[FE-3300]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FishEye (Developer Tools)
Issue type: Bug
Title: HG: Add support for includes/excludes to hg

* Path has been removed from config.xsd and admin screens.
* Include/exclude are present in both, but not checked in code.

Look at how git handles path/include/exclude and abstract out support if possible to reuse the code. Add support for include/exclude into hg slurping.

Have to cope with copies/moves _into_ the watched space (ancestors will not exist, so treat as new files) and copies (ignore) and moves (treat as delete) _out_ of the watched space.

Add slurp tests for include/exclude settings.

[OLMIS-4236]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: Faulty migration in referencedata

When running referencedata migrations on an existing OpenLMIS 3.2 database, one of them fails with the following error:
{noformat}
referencedata_1          | Message    : ERROR: column "type" contains null values
referencedata_1          | Location   : db/migration/20180205211153916__add_type_to_dispensables.sql (/file:/service.jar!/BOOT-INF/classes!/db/migration/20180205211153916__add_type_to_dispensables.sql)
referencedata_1          | Line       : 1
referencedata_1          | Statement  : ALTER TABLE referencedata.dispensables ADD COLUMN type text NOT NULL
{noformat}

*Desired Behavior*
* migrations need to work for users deploying 3.x

[OLMIS-7519]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Task
Title: Add Requistion-less Orders to "View Orders" page

Currently if user enters the Requisition-less Order page, works on it and then comes out of it, there is no possibility to re-enter this page.

We should: 

# Add requisition-less orders to the table on “View Orders” page
# For orders with “Creating” status, there should be an option in “Action” column to edit order and once user clicks on this button, it redirects to the “Create Order” page with saved draft
# Period, start and end date columns should be empty for Requisition-less Orders
# Anything else should be displayed as for standard orders

*AC:*

# Requistion-less Orders are visible on “View Orders” page
# For orders that have status “Creating”, user should see only “Edit” option (icon 
!Screenshot from 2022-03-10 10-41-19.png|width=29,height=24!
) in “Actions” column
# Once user clicks on “Edit”, he is redirected to “Create Order” page with a saved draft for chosen Order

[vals_14]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
Calculate the inventory turnover for US Steel in FY2024.

[vals_20]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
What is Shift4's vendor concentration risk as of Dec 31, 2024?

[OLMIS-1975]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: Font awesome icons not working offline

Font Awesome icons not working offline. Tested this in incognito as well and they weren't loading. See the upper right square...should be a lightening bolt.

