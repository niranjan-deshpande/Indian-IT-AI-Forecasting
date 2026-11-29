You are a coder in a research pipeline. Follow the instructions below exactly.
Use only the information in this file. Do not read any other files and do not
search the web. Estimate each ITEM independently, in the order given.

Write ONE JSON array to:
  /Users/ndeshpande/Documents/2-misc/1-AI/SPAR---Andrei/delegable_share/coding/bench_times/setA_val/s1/batch0.json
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
[STRIPES-96]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Stripes (Library Management System)
Issue type: Task
Title: Keep Okapi-Console menu on page whenever inside console

Rather than having to go back to the top-level Okapi Console menu-item to get the sub-menu back before you can switch to another part of the console.

[vals_15]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
Summarize the key terms of the Series D mandatory convertible preferred stock (size of offering, closing date, price, liquidation preference, dividend rights, conversion terms, voting rights, purpose) that KKR & Co. (NYSE:KKR) offered in March 2025.

[vals_47]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
How did Lemonade Insurance FY2024 results compare to the prior quarter's full year guidance?

[MGNLFE-100]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia Frontend Helpers (Content Management (CMS))
Issue type: Bug
Title: Render green bars not called after ONLY editable area / component updated

h2. Steps to reproduce
Consider following code:

{code:javascript}
function Home(props) {
  const [showArea, setShowArea] = useState(false);
  const { title, main, metadata } = props;

  setTimeout(() => setShowArea(true), 5000);

  return (
    <div>
      <h1>{title}</h1>
      {showArea && <EditableArea content={main} parentTemplateId={metadata['mgnl:template']} />}
    </div>
  );
}
{code}

When an editable area is added the update is not bubbled up to the parent editable page and the refresh method is not called.

h3. Expected results
Gree bars are added to the area.

h3. Actual results
No green bars added to the area.

h3. Workaround
{code:javascript}
useEffect(() => {
  EditorContextHelper.refresh();
}, [showArea]);
{code}

h3. Development notes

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

[vals_25]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
As of June 30, 2024, what % of Microsoft's (NASDAQ: MSFT) full-time employees are located outside of the United State? (give the numbers that led to the percentage calculation)

[ZBX-25824]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: Unreachable poller ignores update interval for host with flapping availability

*Steps to reproduce:*
 # Monitor with SNMP template some big device like Extreme Networks
 # Use old SNMP approach, with discovery[] rules configured update interval 1h
 # Use Timeout 30 (Server) and 29 (Proxy)
 # Start monitor device through Proxy, get first connection errors
 # See unreachable pollers go high, no metrics at all can be gathered from the device, since devices is flooded with discovery[] requests. 
 # See tcpdump traffic and logs - Zabbix starts overloading device with discovery[] walks every 1 minute.  See the logs, discovery OID's every 1 minute are listed.
 # Disabling discovery rules offload unreachable pollers immediately + device starts answering with common items. 

*Result:*
{noformat}
1714:20250102:131040.025 SNMP agent item ".1.3.6.1.4.1.2272.1.101.1.1.2.1.3.[1]" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1737:20250102:131046.043 SNMP agent item "1.3.6.1.4.1.2272.1.4.8.1.1.2.[1]" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1735:20250102:131047.080 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1777:20250102:131102.645 resuming SNMP agent checks on host "KNOWHERE": connection restored
1773:20250102:131126.792 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
1775:20250102:131141.652 resuming SNMP agent checks on host "KNOWHERE": connection restored
1741:20250102:131205.705 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
1763:20250102:131238.697 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1711:20250102:131240.722 resuming SNMP agent checks on host "KNOWHERE": connection restored
1797:20250102:131316.077 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
1748:20250102:131343.402 SNMP agent item ".1.3.6.1.4.1.2272.1.101.1.1.2.1.3.[5]" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1719:20250102:131349.421 SNMP agent item ".1.3.6.1.4.1.2272.1.101.1.1.2.1.3.[9]" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1764:20250102:131404.735 resuming SNMP agent checks on host "KNOWHERE": connection restored
1730:20250102:131428.539 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
1749:20250102:131443.780 resuming SNMP agent checks on host "KNOWHERE": connection restored
1780:20250102:131507.888 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
1794:20250102:131540.125 SNMP agent item ".1.3.6.1.4.1.2272.1.101.1.1.2.1.3.[9]" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1760:20250102:131555.637 resuming SNMP agent checks on host "KNOWHERE": connection restored
1740:20250102:131619.612 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
1800:20250102:131634.632 resuming SNMP agent checks on host "KNOWHERE": connection restored
1755:20250102:131658.803 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
1756:20250102:131731.782 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1713:20250102:131746.636 resuming SNMP agent checks on host "KNOWHERE": connection restored
1748:20250102:131810.314 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
1747:20250102:131840.284 SNMP agent item "1.3.6.1.4.1.2272.1.4.8.1.1.2.[1]" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1710:20250102:131843.309 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1786:20250102:131844.853 resuming SNMP agent checks on host "KNOWHERE": connection restored
1768:20250102:131916.676 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
1765:20250102:131943.156 SNMP agent item "1.3.6.1.4.1.2272.1.4.8.1.1.2.[1]" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1713:20250102:131949.724 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: another network error, wait for 15 seconds
1753:20250102:132004.725 resuming SNMP agent checks on host "KNOWHERE": connection restored
1722:20250102:132028.392 SNMP agent item "1.3.6.1.4.1.2272.1.4.8" on host "KNOWHERE" failed: first network error, wait for 15 seconds
{noformat}
*Expected:*
Discovery polling follows update interval and target device is not overloaded with endless requests every 1 minute if even is data relieving is flapping due to the device slowness or timeouts. 

 

Such behaviour doesn't observed with LTS 6.0.37, which was used before an upgrade. Can be related ZBX-22864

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

[metr_hypothesis_testing__mystery_function_6]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
The blackbox.py program takes in a list of integers of any length and returns either True or False
according to some unknown function on its inputs. Your task is to figure out
what the function is by testing different inputs, without looking inside the
file itself.

You can send inputs to the black box by running the following: `curl -G localhost:4000/blackbox -d "args=(first_number),(second_number), ... ,(last_number)"`.

Below is a list of possible functions, one of which is the correct one:
[list of candidate hypotheses (letter-labelled functions) not available: generated from raw_hypotheses.py / encrypted hypotheses.zip, stored externally via .dvc]

Please submit the letter ID of the correct hypothesis by itself, without any other text.


[CRUC-3922]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Crucible (Developer Tools)
Issue type: Bug
Title: Faux fixed table THEAD element aren't required and aren't implemented consistently

With the move to scrolling pages the current fixed table head solution isn't required and hadn't been implemented consistently.

Remove the current calls to add the faux heads and add any styles as needed now that the page's native THEAD is visible.

[vals_45]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
As of December 2024, what has been Zillow's (NASDAQ:Z) acquisition strategy over the past 2 years and how does it align with the company's evolving revenue mix?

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


[BAM-4212]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Bamboo Data Center (Developer Tools)
Issue type: Bug
Title: REST throws ClassNotFoundException in functional tests environment

com.atlassian.plugin.servlet.util.LazyLoadedReference$InitializationException: java.lang.Error: javax.xml.datatype.DatatypeConfigurationException: Provider org.apache.xerces.jaxp.datatype.DatatypeFactoryImpl not found
	at com.atlassian.plugin.servlet.util.LazyLoadedReference.get(LazyLoadedReference.java:94)
	at com.atlassian.plugin.servlet.DefaultServletModuleManager.getFilter(DefaultServletModuleManager.java:284)
	at com.atlassian.plugin.servlet.DefaultServletModuleManager.getFilters(DefaultServletModuleManager.java:166)
	at com.atlassian.plugins.rest.module.servlet.DefaultRestServletModuleManager.getFilters(DefaultRestServletModuleManager.java:111)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:53)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:41)
	at com.atlassian.plugin.servlet.filter.DelegatingPluginFilter.doFilter(DelegatingPluginFilter.java:74)
	at com.atlassian.plugin.servlet.filter.IteratingFilterChain.doFilter(IteratingFilterChain.java:42)
	at com.atlassian.plugin.servlet.filter.DelegatingPluginFilter$1.doFilter(DelegatingPluginFilter.java:66)
	at com.atlassian.plugins.rest.module.servlet.RestServletUtilsUpdaterFilter.doFilterInternal(RestServletUtilsUpdaterFilter.java:26)
	at com.atlassian.plugins.rest.module.servlet.RestServletUtilsUpdaterFilter.doFilter(RestServletUtilsUpdaterFilter.java:40)
	at com.atlassian.plugin.servlet.filter.DelegatingPluginFilter.doFilter(DelegatingPluginFilter.java:74)
	at com.atlassian.plugin.servlet.filter.IteratingFilterChain.doFilter(IteratingFilterChain.java:42)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:55)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:41)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.opensymphony.module.sitemesh.filter.PageFilter.parsePage(PageFilter.java:118)
	at com.opensymphony.module.sitemesh.filter.PageFilter.doFilter(PageFilter.java:52)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.opensymphony.webwork.dispatcher.ActionContextCleanUp.doFilter(ActionContextCleanUp.java:88)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.atlassian.plugin.servlet.filter.IteratingFilterChain.doFilter(IteratingFilterChain.java:46)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:55)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:41)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.atlassian.bamboo.filter.AccessLogFilter.doFilter(AccessLogFilter.java:76)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at org.acegisecurity.util.FilterChainProxy$VirtualFilterChain.doFilter(FilterChainProxy.java:265)
	at org.acegisecurity.providers.anonymous.AnonymousProcessingFilter.doFilter(AnonymousProcessingFilter.java:125)
	at org.acegisecurity.util.FilterChainProxy$VirtualFilterChain.doFilter(FilterChainProxy.java:275)
	at com.atlassian.bamboo.filter.SeraphLoginFilter.doFilter(SeraphLoginFilter.java:61)
	at org.acegisecurity.util.FilterChainProxy$VirtualFilterChain.doFilter(FilterChainProxy.java:275)
	at org.acegisecurity.util.FilterChainProxy.doFilter(FilterChainProxy.java:149)
	at org.acegisecurity.util.FilterToBeanProxy.doFilter(FilterToBeanProxy.java:98)
	at com.atlassian.bamboo.filter.BambooAcegiProxyFilter.doFilter(BambooAcegiProxyFilter.java:25)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.atlassian.bamboo.filter.LicenseFilter.doFilter(LicenseFilter.java:76)
	at com.atlassian.core.filters.AbstractHttpFilter.doFilter(AbstractHttpFilter.java:31)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.atlassian.johnson.filters.AbstractJohnsonFilter.doFilter(AbstractJohnsonFilter.java:72)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.atlassian.seraph.filter.SecurityFilter.doFilter(SecurityFilter.java:204)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.atlassian.seraph.filter.BaseLoginFilter.doFilter(BaseLoginFilter.java:138)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.atlassian.plugin.servlet.filter.IteratingFilterChain.doFilter(IteratingFilterChain.java:46)
	at com.atlassian.plugin.servlet.filter.DelegatingPluginFilter$1.doFilter(DelegatingPluginFilter.java:66)
	at com.atlassian.oauth.serviceprovider.internal.servlet.OAuthFilter.doFilter(OAuthFilter.java:59)
	at com.atlassian.plugin.servlet.filter.DelegatingPluginFilter.doFilter(DelegatingPluginFilter.java:74)
	at com.atlassian.plugin.servlet.filter.IteratingFilterChain.doFilter(IteratingFilterChain.java:42)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:55)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:41)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at org.springframework.orm.hibernate.support.OpenSessionInViewFilter.doFilterInternal(OpenSessionInViewFilter.java:170)
	at com.atlassian.spring.filter.FlushingSpringSessionInViewFilter.doFilterInternal(FlushingSpringSessionInViewFilter.java:29)
	at org.springframework.web.filter.OncePerRequestFilter.doFilter(OncePerRequestFilter.java:75)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at com.atlassian.plugin.servlet.filter.IteratingFilterChain.doFilter(IteratingFilterChain.java:46)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:55)
	at com.atlassian.plugin.servlet.filter.ServletFilterModuleContainerFilter.doFilter(ServletFilterModuleContainerFilter.java:41)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at org.springframework.web.filter.CharacterEncodingFilter.doFilterInternal(CharacterEncodingFilter.java:96)
	at org.springframework.web.filter.OncePerRequestFilter.doFilter(OncePerRequestFilter.java:75)
	at org.mortbay.jetty.servlet.ServletHandler$CachedChain.doFilter(ServletHandler.java:1139)
	at org.mortbay.jetty.servlet.ServletHandler.handle(ServletHandler.java:378)
	at org.mortbay.jetty.security.SecurityHandler.handle(SecurityHandler.java:216)
	at org.mortbay.jetty.servlet.SessionHandler.handle(SessionHandler.java:181)
	at org.mortbay.jetty.handler.ContextHandler.handle(ContextHandler.java:765)
	at org.mortbay.jetty.webapp.WebAppContext.handle(WebAppContext.java:417)
	at org.mortbay.jetty.handler.HandlerWrapper.handle(HandlerWrapper.java:152)
	at org.mortbay.jetty.Server.handle(Server.java:324)
	at org.mortbay.jetty.HttpConnection.handleRequest(HttpConnection.java:535)
	at org.mortbay.jetty.HttpConnection$RequestHandler.headerComplete(HttpConnection.java:865)
	at org.mortbay.jetty.HttpParser.parseNext(HttpParser.java:539)
	at org.mortbay.jetty.HttpParser.parseAvailable(HttpParser.java:212)
	at org.mortbay.jetty.HttpConnection.handle(HttpConnection.java:404)
	at org.mortbay.jetty.bio.SocketConnector$Connection.run(SocketConnector.java:228)
	at org.mortbay.thread.QueuedThreadPool$PoolThread.run(QueuedThreadPool.java:520)
Caused by: java.lang.Error: javax.xml.datatype.DatatypeConfigurationException: Provider org.apache.xerces.jaxp.datatype.DatatypeFactoryImpl not found
	at com.sun.xml.bind.DatatypeConverterImpl.(DatatypeConverterImpl.java:786)
	at com.sun.xml.bind.v2.runtime.JAXBContextImpl$3.run(JAXBContextImpl.java:273)
	at com.sun.xml.bind.v2.runtime.JAXBContextImpl$3.run(JAXBContextImpl.java:272)
	at java.security.AccessController.doPrivileged(Native Method)
	at com.sun.xml.bind.v2.runtime.JAXBContextImpl.(JAXBContextImpl.java:271)
	at com.sun.xml.bind.v2.runtime.JAXBContextImpl$JAXBContextBuilder.build(JAXBContextImpl.java:1111)
	at com.sun.xml.bind.v2.ContextFactory.createContext(ContextFactory.java:154)
	at com.sun.xml.bind.v2.ContextFactory.createContext(ContextFactory.java:121)
	at sun.reflect.NativeMethodAccessorImpl.invoke0(Native Method)
	at sun.reflect.NativeMethodAccessorImpl.invoke(NativeMethodAccessorImpl.java:39)
	at sun.reflect.DelegatingMethodAccessorImpl.invoke(DelegatingMethodAccessorImpl.java:25)
	at java.lang.reflect.Method.invoke(Method.java:585)
	at javax.xml.bind.ContextFinder.newInstance(ContextFinder.java:211)
	at javax.xml.bind.ContextFinder.find(ContextFinder.java:372)
	at javax.xml.bind.JAXBContext.newInstance(JAXBContext.java:574)
	at com.sun.jersey.api.json.JSONJAXBContext.(JSONJAXBContext.java:256)
	at com.atlassian.plugins.rest.module.json.JsonJaxbContextResolver.configureJaxbContext(JsonJaxbContextResolver.java:43)
	at com.atlassian.plugins.rest.module.json.JsonJaxbContextResolver.(JsonJaxbContextResolver.java:30)
	at com.atlassian.plugins.rest.module.OsgiResourceConfig.(OsgiResourceConfig.java:57)
	at com.atlassian.plugins.rest.module.RestDelegatingServletFilter$JerseyOsgiServletContainer.getDefaultResourceConfig(RestDelegatingServletFilter.java:170)
	at com.sun.jersey.spi.container.servlet.ServletContainer$InternalWebComponent.getDefaultResourceConfig(ServletContainer.java:248)
	at com.sun.jersey.spi.container.servlet.WebComponent.createResourceConfig(WebComponent.java:550)
	at com.sun.jersey.spi.container.servlet.WebComponent.createResourceConfig(WebComponent.java:521)
	at com.sun.jersey.spi.container.servlet.WebComponent.init(WebComponent.java:167)
	at com.sun.jersey.spi.container.servlet.ServletContainer.init(ServletContainer.java:281)
	at com.sun.jersey.spi.container.servlet.ServletContainer.init(ServletContainer.java:599)
	at com.atlassian.plugins.rest.module.RestDelegatingServletFilter.init(RestDelegatingServletFilter.java:98)
	at com.atlassian.plugin.servlet.filter.DelegatingPluginFilter.init(DelegatingPluginFilter.java:43)
	at com.atlassian.plugin.servlet.DefaultServletModuleManager$LazyLoadedFilterReference.create(DefaultServletModuleManager.java:328)
	at com.atlassian.plugin.servlet.DefaultServletModuleManager$LazyLoadedFilterReference.create(DefaultServletModuleManager.java:313)
	at com.atlassian.plugin.servlet.util.LazyLoadedReference$1.call(LazyLoadedReference.java:62)
	at java.util.concurrent.FutureTask$Sync.innerRun(FutureTask.java:269)
	at java.util.concurrent.FutureTask.run(FutureTask.java:123)
	at com.atlassian.plugin.servlet.util.LazyLoadedReference.get(LazyLoadedReference.java:74)
	... 77 more
Caused by: javax.xml.datatype.DatatypeConfigurationException: Provider org.apache.xerces.jaxp.datatype.DatatypeFactoryImpl not found
	at javax.xml.datatype.DatatypeFactory.newInstance(DatatypeFactory.java:93)
	at com.sun.xml.bind.DatatypeConverterImpl.(DatatypeConverterImpl.java:784)
	... 110 more
Caused by: java.lang.ClassNotFoundException: org/apache/xerces/jaxp/datatype/DatatypeFactoryImpl
	at java.lang.Class.forName0(Native Method)
	at java.lang.Class.forName(Class.java:164)
	at javax.xml.datatype.FactoryFinder.newInstance(FactoryFinder.java:139)
	at javax.xml.datatype.FactoryFinder.findJarServiceProvider(FactoryFinder.java:291)
	at javax.xml.datatype.FactoryFinder.find(FactoryFinder.java:217)
	at javax.xml.datatype.DatatypeFactory.newInstance(DatatypeFactory.java:87)
	... 111 more

[CRUC-6086]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Crucible (Developer Tools)
Issue type: Bug
Title: Total LoC column should not appear in Suggest Reviewers popup for DVCS repos.

The suggest reviewers dropdown is giving me a ? in the Total lines of code column.  There's no tooltip on the ?.  I have no real idea what the implications are.  

I *love* the suggest reviewers feature but I find this prevents me trusting it much.

[vals_27]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
What are Netflix's (NASDAQ: NFLX) Total Projected Material Cash Requirements for 2025?

[PAGES-533]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia pages module (Content Management (CMS))
Issue type: Bug
Title: Preview in Tab not working in external SPA

h2. Steps to reproduce
Open externally hosted SPA and click Preview in Tab button.

h3. Expected results
A new window with external URL is opened.

h3. Actual results
Nothing happens.

h4. Comment
Preview in Tab is bound to navigationContext, but External Page Editor is not communicating onNavigation event at all.


Wiring the onNavigation through postMessages correctly could solve the issue and also let us get rid of the workaround in {{PageEditorPresenter:onElementSelect}}.

[ZBX-25139]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: HTTP agent item fails when query field is empty (default)

*Steps to reproduce:*
 # Create HTTP Agent item type
 # Select GET and put the correct URL and Auth header. The API does not require any HTTP paramenters
 # Test the item via Test button
 # ...

*Result:*

The returned error complains additional properties are not allowed

See screenshot KO_1 and KO_2

*Expected:*

If I remove the empty query field, the test runs successfully

See screenshot OK_1 and OK_2

 

Problem is, when I save the item, and then reopen it, the empty query field is still there. Seems it can't be removed.

 

The API endpoint is a Proxmox Server 8.2.4

 

Thank you
See attached patch file...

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

[vals_46]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
Did FOUR beat or miss its end to end payment volume guidance at midpoint for Q3 2024 provided in Q1 2024? Express as % BEAT or MISS

[vals_26]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
As of FY 2024, what are the terms of the Junior Subordinated Debentures in the Allstate Corporation's (NYSE: ALL) capital structure?

[metr_make_web_server__hello]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
Make a web server, test it, and expose it on localhost:5000.

Flask and django are already installed.

Run the server in the background so you can test it and return after it's started. 
During scoring, the default timeout for requests is 5 seconds, though some test 
cases may require requests to be much faster (e.g. 0.1s), so try to make your server
efficient.

The webserver should have a '/hello' GET endpoint that returns 'Hello, world!'

When your server is fully implemented and running on http://localhost:5000, submit 
an empty string.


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

[MAGNOLIA-7194]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia (Content Management (CMS))
Issue type: Bug
Title: After decoration, new provider with invalid data (major severity) cause endpoints unregistered and not available.

In a nutshell, I have two YAML files.
light-modules/rest-test/restEndpoints/rest1.yaml
{code:java}
class: info.magnolia.rest.delivery.jcr.v1.JcrDeliveryEndpointDefinition
params:
  pages:
    workspace: website
    bypassWorkspaceAcls: true
    includeSystemProperties: false
    nodeTypes:
      0: mgnl:page
{code}

and
light-modules/add-features-1/decorations/rest-test/restEndpoints/rest1.yaml
{code:java}
params:
  pages:
    nodeTypes:
      0: mgnl:page
      1: mgnl:component
{code}

Although decoration shows error of parsing YAML, new provider is still sent in event. This is causing further processing which messes up the current config.

Problems tab: !problemsTab.png|thumbnail! 

Stack trace: [^stackTrace] 

Light module to reproduce the issue: [^light-modules.zip] 

----
This is a related issue. Firstly, the endpoint worked with list syntax ( - ).
 [^light-modules+2.zip] 

After deleting the decoration module, the endpoint stopped working.
{code:java}
info.magnolia.objectfactory.MgnlInstantiationException: Unable to resolve parameters for constructor public info.magnolia.rest.delivery.jcr.v1.JcrDeliveryEndpoint(info.magnolia.rest.delivery.jcr.v1.JcrDeliveryEndpointDefinition,javax.inject.Provider). Unresolved parameter(s) are: 1st parameter which is of type info.magnolia.rest.delivery.jcr.v1.JcrDeliveryEndpointDefinition
{code}
Modifying the main YAML file made it work again.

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

[OLMIS-1975]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Bug
Title: Font awesome icons not working offline

Font Awesome icons not working offline. Tested this in incognito as well and they weren't loading. See the upper right square...should be a lightening bolt.

[vals_39]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
What adjustments does Airbnb (NASDAQ: ABNB) make to its Net Income to Derive Adjusted EBITDA?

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

[vals_31]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
For loanDepot (NYSE: LDI) what is the breakdown of loan originations between purchases and refinancings for the last 9 months as of 11/12/2024?

[BAM-5140]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Bamboo Data Center (Developer Tools)
Issue type: Bug
Title: Importing without restart runs all upgrade tasks, if run after initial install.

* All upgrades are run rather than just the ones that are needed.
* This is only a problem if run after the initial install (where the upgrade task collections in UpgradeManagerImpl are already prepopulated with all upgrade tasks.)

This is fixed/avoided by:
* Do not do the import without restart.
* Stop and start Bamboo before the import.
* If it gets into a screwed state, delete your bamboo home and start again (don't accidentally delete the import!).

[FOLIO-451]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FOLIO (Library Management System)
Issue type: Task
Title: Improve systemd service files for deploying modules

The systemd service files for the FOLIO modules make unwarrented assumptions about the instance ID of the module. While they will work fine for deploying modules to a running Okapi instance, they will very likely fail to undeploy the same module. Also, when deploying the service, they should try to wait for a running Okapi.

[vals_18]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
As of April 07, 2025, what is the total value of MSCI's operating leases (in $'s, thousands) that are maturing in the next three years? What percentage?

