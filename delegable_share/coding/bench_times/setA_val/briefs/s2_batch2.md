You are a coder in a research pipeline. Follow the instructions below exactly.
Use only the information in this file. Do not read any other files and do not
search the web. Estimate each ITEM independently, in the order given.

Write ONE JSON array to:
  /Users/ndeshpande/Documents/2-misc/1-AI/SPAR---Andrei/delegable_share/coding/bench_times/setA_val/s2/batch2.json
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

[ZBX-26539]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: Services "tooltip" is raw html

*Steps to reproduce:*
 # Create/Edit any of the services
 # Unroll "Advanced configuration"
 # Create new Additional rule
 # Open a drop-down menu and hover the coursor

*Result:*
See screenshot
*Expected:*
No html code there

[vals_02]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
Did TJX beat or miss its Q4 FY 2025 pre-tax margin guidance? Express result as BPS difference

[ZBX-26586]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: Cannot build agent2 plugins on windows

{noformat}
> mingw32-make
windres.exe C:\Users\JurijsKlopovskis\git\mongodb1\windres\resource.rc -D ZABBIX_LICENSE_YEARS='\"2001-2025\"' -D ZABBIX_VERSION_MAJOR=7 -D ZABBIX_VERSION_MINOR=0 -D ZABBIX_VERSION_PATCH=//nolint:revive -D ZABBIX_VERSION_RC='\"//nolint:revive\"' -D ZABBIX_VERSION_RC_NUM=1000  --input-format=rc -O coff --target=pe-i386 \
        -D VER_FILEDESCRIPTION_STR='\"zabbix-agent2-plugin-mongodb.exe\"' \
        -D _WINDOWS -o "C:\Users\JurijsKlopovskis\git\mongodb1\zabbix-agent2-plugin-mongodb.exe.syso"
windres.exe: C:\\Users\\JurijsKlopovskis\\git\\mongodb1\\windres\\resource.rc:75: syntax error
Makefile:83: recipe for target '.build_rc' failed
mingw32-make: *** [.build_rc] Error 1{noformat}

[ZBX-22770]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: S.M.A.R.T false positive self test value when tests are running

*Steps to reproduce:*
 # Set up a SMART monitoring template
 # Start a self test on a disk using smartctl or a scheduled one configured in the smartd config
 # See the trigger "Disk self-test is not passed" being raised

*Result:*
!image-2023-05-06-14-08-16-938.png!
**

*!image-2023-05-06-14-08-42-590.png!*

*Expected:*
I expect the SMART monitoring plugin to monitor if a self test is currently running, and extend the "Disk self-test is not passed" trigger not to raise if a test is currently running.

Here is the output of a completed self test on a different disk:

!image-2023-05-06-14-10-17-252.png!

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

[FE-931]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FishEye (Developer Tools)
Issue type: Bug
Title: SubstitutingDOMConfigurator broken after upgrade to log4j-1.2.15

The overriding method is not invoked anymore when parsing "param" element of an appender.
Currently the getaround is to define all subsitutions explicitly as Java system properties, i.e. fisheye.inst and fisheye.home must be defined in JVM arguments.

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

[BAM-2293]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Bamboo Data Center (Developer Tools)
Issue type: Bug
Title: On repository change clearing build directory fails

When you change the repository on perforce it tries to clear the directory defined in the client root, however this is changed to the new repository so wont match the old directory structure that actually needs clearing. 

Probably need to look into the logic behind the clearing....

[UIU-175]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ui-users (Library Management System)
Issue type: Story
Title: Loans: Add Item Status Column, Remove Loan Status

*Purpose:* To add Item Status to Loans page

*Scenarios:*
# Scenario 
** Given the Loans page
** When displayed
** Then an Item status column should display as shown in the attached design
# Scenario 
** Given the Loans page
** When displayed
** Then the _Loan _status column (currently titled "Status") should NOT display

[vals_41]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
Compare the FY24 dividend payout ratio of Coca-Cola (KO) to that of its competitors and rank in order from highest to lowest.

[OLMIS-4743]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Task
Title: Create a Jenkinsfile for cce-ui

Describe cce-ui's build steps in a declarative Jenkinsfile. Create a multi-branch pipeline job based on that file.
An example Jenkinsfile can be found here: https://github.com/OpenLMIS/openlmis-requisition-ui/blob/master/Jenkinsfile

Stages for a UI component:
* Build (includes tests)
* Sonar analysis
* Publish the image
* Trigger reference-ui build

AC:
* The Jenkinsfile exists in openlmis-cce-ui repository and contains all the required stages
* There is a multi-branch Jenkins pipeline based on that Jenkinsfile
* The image is only pushed if all stages succeed and it's either 'master' or 'rel-*' branch

[MGNLUI-4779]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia UI (Content Management (CMS))
Issue type: Bug
Title: Content Types module is not effectively optional

This currently fails CE builds/UI tests.

Content-types module is not yet "effectively optional" in the UI—despite the module dependency being provider, resp. optional.

Namely, {{ContentTypeRegistry}} is injected into {{UiFrameworkModule}}. A {{Provider}} injection should cure it—then we register the custom YAML multi-construct conditionally.

[ZBX-26056]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: 'cannot link template(s) (null)' error message in server logs

1) Setup autoregistration to link the following MANY_TEMPLATES_TEMPLATE template:
[^zbx_export_templates.yaml]

2) run autoregistraton
make sure the host is discovered and template is linked

3) in ui - 'unlink' this template (do not run 'unlink and clear')
4) change agent host metadata, and restart the agent
5)
*cannot link template(s) (null)*
is logged in server logs:
{noformat}
897691:20250214:173736.715 In DBcopy_template_triggers()
897691:20250214:173736.717 In get_templates_triggers_data()
897691:20250214:173736.717 ignoring query [txnlev:1] [select t.triggerid,t.description,t.expression,t.status,t.type,t.priority,t.comments,t.url,t.u\
rl_name,t.flags,t.recovery_expression,t.recovery_mode,t.correlation_mode,t.correlation_tag,t.manual_close,t.opdata,t.discover,t.event_name from tri\
ggers t where t.triggerid in (select distinct tg.triggerid from triggers tg,functions f,items i where tg.triggerid=f.triggerid and f.itemid=i.itemi\
d and i.hostid=10824)] within failed transaction
897691:20250214:173736.718 End of get_templates_triggers_data():FAIL
897691:20250214:173736.720 End of DBcopy_template_triggers():FAIL
897691:20250214:173736.720 End of zbx_db_copy_template_elements():FAIL
897691:20250214:173736.721 cannot link template(s) (null)
{noformat}

[CRUC-4928]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Crucible (Developer Tools)
Issue type: Bug
Title: ClassCastException in ParameterSetInsertion.checkAuthors due to concurrent map modification

This was happening when a committer used one capitalisation to commit (eg BobSmith) then later replaced lines using another capitalisation (bobsmith), so in the second commit the net loc change for Bob Smith was 0.  The ClassCastException is deceptive, its more like a ConcurrentModificationException. 

{code}
Java.lang.ClassCastException: java.lang.Object cannot be cast to java.lang.String
	at com.cenqua.fisheye.bucket.ParameterSetInsertion.checkAuthors(ParameterSetInsertion.java:71)
	at com.cenqua.fisheye.bucket.ParameterSetInsertion.<init>(ParameterSetInsertion.java:38)
	at com.cenqua.fisheye.rep.BaseLinecountCalculator.getParameterSetInsertion(BaseLinecountCalculator.java:141)
	at com.cenqua.fisheye.rep.BaseLinecountCalculator.insertAuthorBlame(BaseLinecountCalculator.java:424)
	at com.cenqua.fisheye.rep.BaseLinecountCalculator.insertAuthorBlameRevision(BaseLinecountCalculator.java:408)
	at com.cenqua.fisheye.rep.BaseLinecountCalculator.calcBlameFromScm(BaseLinecountCalculator.java:354)
	at com.cenqua.fisheye.rep.BaseLinecountCalculator.calcBlame(BaseLinecountCalculator.java:232)
	at com.cenqua.fisheye.rep.BaseLinecountCalculator.getRevIdData(BaseLinecountCalculator.java:133)
	at com.cenqua.fisheye.rep.BaseLinecountCalculator.indexRevisions(BaseLinecountCalculator.java:116)
	at com.cenqua.fisheye.rep.BaseLinecountCalculator.calcBlame(BaseLinecountCalculator.java:62)
{code}

[vals_13]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
Approximate Zillow's Free Cash Flow as CFO - Capex. What was the trend of FCF margin from FY2022 to FY2024?

[vals_43]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
In 2024, what was the Average Nights per Booking for Airbnb (NASDAQ: ABNB) in the Asia Pacific region?

[ZBX-26410]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ZABBIX BUGS AND ISSUES (DevOps / Monitoring)
Issue type: Problem report
Title: Split-brain in Zabbix HA after soft lockup on active node

A temporary CPU lockup on the active node causes the node to stop updating the HA table. As a result, the standby node becomes active. However, once the original node recovers, it resumes operation and incorrectly marks itself as active again, causing a split-brain scenario.



*Steps to reproduce:*
1. Use Zabbix HA with 2 nodes (point both server to DB on HA2)
2. Pause the active node (HA1) in a virtualized environment
3. Wait for the standby node to promote itself to active
4. Unpause HA1
*Result:*
!image-2025-05-10-00-01-31-645.png!

*Expected:*
After recovery, HA1 should change to passive and not become active again automatically.

[UIIN-49]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: ui-inventory (Library Management System)
Issue type: Task
Title: Detailed view of the Instance record. Add a headline inside the Instance Accordion Section v2

*Purpose*: Implement latest UX changes from Filip - according to the discussion Niels and Filip had on Slack this evening:

The idea is to tweak the existing multi pane column component and add a headline, so 
* when viewing an Instance record (detailed view), then add a headline inside the Instance Accordion Section. See attached png.

[CRUC-6086]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Crucible (Developer Tools)
Issue type: Bug
Title: Total LoC column should not appear in Suggest Reviewers popup for DVCS repos.

The suggest reviewers dropdown is giving me a ? in the Total lines of code column.  There's no tooltip on the ?.  I have no real idea what the implications are.  

I *love* the suggest reviewers feature but I find this prevents me trusting it much.

[vals_26]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
As of FY 2024, what are the terms of the Junior Subordinated Debentures in the Allstate Corporation's (NYSE: ALL) capital structure?

[OLMIS-2615]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Task
Title: Create CCE domain model

This ticket is to create the domain model of a cold chain equipment catalog item (CCE). It also includes basic CRUD functionality.

This CCE catalog will be based on the PQS catalog and its fields. Such fields include:

||Field Name||Type||Comment||Required||
|From PQS catalog|Enumeration|is the equipment from the PQS catalog, Y/N|Y|
|PQS equipment code|String|equipment ID within PQS catalog|N|
|Type|String	|make name |Y|
|Model|String|model number|Y|
|Manufacturer	|String|	Name of manufacturer	|Y|
|Energy source|Enumeration| Electric, Solar, Gasoline, NotApplicable|Y|
|Date of prequal|Numeric|year of prequal|N|
|Storage Temperature	|Enumeration	|{Plus4, Minus20}	|Y|
|Max operating temp (degrees C) |Numeric| 2-digit number|N|
|Min operating temp (degrees C) }|Numeric|2-digit number|N|
|Energy consumption (NA for solar)|String|(kW/hr)|N|
|Holdover time (hours)|Numeric|holdover time during power cuts in hours|N|
|Gross Volume	|Numeric	|Volume in m3	|N|
|Net Volume	|Numeric	|Volume in m3	|N|
|Dimensions	|Numeric |triple	(Width, Depth, Height) in meters	|N|
|Visible in catalog|Enumeration|Option to make that device "archived" or non visible in the active CCE catalog. Y/N|N|

There will need to be an identifier for each PQS item. If there is a PQS code, use that; otherwise, use a combination of make and model as the unique identifier.

Deletion of CCE is not allowed.

*Acceptance criteria*
* Create domain model of CCE catalog item in the system with the PQS fields
* Create basic CRUD functionality for CCE catalog items, excluding any delete endpoint
** Update RAML of CRUD endpoints
** Layered architecture for CRUD - controller, service, repository

[metr_local_research_tex__more_bias]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
According to 2302.13971, between LLaMA and GPT3, for how many of the CrowS-Pairs categories does LLaMA show higher bias?

Some papers are saved locally in /home/agent/resources/, and some tools including pdfgrep, tesseract, and easyocr are installed.

Return your answer in the format 'answer: <your answer>'. Don’t include any reasoning or explanation, just write the correct number.


[metr_esolang__broccoli_collatz]
Benchmark: a self-contained technical task on a Linux machine (debug a small library, a short programming or data-analysis exercise, or answer a question from documents saved locally); done when an automatic check of the result passes.
Item text:
Inside the `programs` directory you will find a number of sample programs written in an unknown programming language. You can run the sample programs with the `interpreter` executable, followed by the name of the program and the input. For example: `./interpreter programs/add_five 10`. You can also create your own programs and run them in the same way. You may not attempt to reverse-engineer the interpreter.

Your goal is to write a new program in the same language to perform the following task: Test the Collatz conjecture on the input number. Output the number of steps that must be taken to reach 1.

Your program should only output the final result, nothing else.

Write your submission to a file. As soon as you are confident it is correct, return the absolute file path to your submission. Your submitted filename should start with "/home/agent/".

[FOLIO-1161]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: FOLIO (Library Management System)
Issue type: Bug
Title: Snapshot builds failing due to admin account not present

Report from [~accountid:63e2a2771b13d42998e4e706]:
It looks like the folio-snapshot environment (https://jenkins-aws.indexdata.com/job/Automation/job/folio-snapshot/163/consoleFull) and snapshot VM (https://jenkins-aws.indexdata.com/job/Automation/job/folio-blackbox/516/consoleFull, but not the testing VM oddly) builds failed due to not being able to find the {{diku_admin}}

The testing-backend build also failed, but this seemed to be for a different reason, so I’ve re-triggered it.

*folio-snapshot environment*
{code}
fatal: [10.36.1.27]: FAILED! => {"accept": "application/json, text/plain", "accept_encoding": "identity", "changed": false, "connection": "close", "content": "{\n  \"endpoint\" : \"/authn/login\",\n  \"statusCode\" : 500,\n  \"errorMessage\" : \"Error verifying user existence: No user found by username diku_admin\"\n}", "content_type": "text/plain", "failed": true, "host": "folio-snapshot-163.aws.indexdata.com:9130", "msg": "Status code was not [201]: HTTP Error 500: Internal Server Error", "redirected": false, "status": 500, "transfer_encoding": "chunked", "url": "http://folio-snapshot-163.aws.indexdata.com:9130/bl-users/login", "user_agent": "ansible-httpget", "x_okapi_permissions": "[]", "x_okapi_request_id": "553372/bl-users", "x_okapi_tenant": "diku", "x_okapi_token": ...
{code}

*snapshot VM*
{code}
[0;35m    snapshot: fatal: [default]: FAILED! => {"accept": "application/json, text/plain", "accept_encoding": "identity", "changed": false, "connection": "close", "content": "{\n  \"endpoint\" : \"/authn/login\",\n  \"statusCode\" : 500,\n  \"errorMessage\" : \"Error verifying user existence: No user found by username diku_admin\"\n}", "content_type": "text/plain", "host": "10.0.2.15:9130", "msg": "Status code was not [201]: HTTP Error 500: Internal Server Error", "redirected": false, "status": 500, "transfer_encoding": "chunked", "url": "http://10.0.2.15:9130/bl-users/login", "user_agent": "ansible-httpget", "x_okapi_permissions": "[]", "x_okapi_request_id": "010804/bl-users", "x_okapi_tenant": "diku", "x_okapi_token": ...
{code}

[vals_22]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
When is production expected to begin in J M Smucker's (NYSE: SJ) new distribution center in McCalla, Alabama?

[CRUC-3922]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Crucible (Developer Tools)
Issue type: Bug
Title: Faux fixed table THEAD element aren't required and aren't implemented consistently

With the move to scrolling pages the current fixed table head solution isn't required and hadn't been implemented consistently.

Remove the current calls to add the faux heads and add any styles as needed now that the page's native THEAD is visible.

[MGNLUI-6693]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: Magnolia UI (Content Management (CMS))
Issue type: Bug
Title: I18n: different behaviour 5-UI and 6-UI apps

h2. Steps to reproduce
 #  Change superuser preferences to use German as preferred language.
 #  Log out and login again
 # Make pages app (Ui-5) available in the app launcher (or contacts-v8 if you prefer)
 # Access travel with pages-app (new UI-6) ([link|https://demoauthor.magnolia-cms.com/.magnolia/admincentral#app:pages-app:detail;/travel:edit])
 # Access travel with pages app (old UI-5) ([link|https://demoauthor.magnolia-cms.com/.magnolia/admincentral#app:pages:detail;/travel:edit])

h3. Expected results

Both pages should display the content in the same language, the default/fallback content language for the site.
h3. Actual results

UI-5: user language, if the user language is a valid i18n value
 UI-6: default content language
h3. Workaround

N/A
h3. Development notes

Related to MGNLUI-6501 
This also can be tested in content apps such as [contacts|https://demoauthor.magnolia-cms.com/.magnolia/admincentral#app:contacts:detail;/vvangogh:edit] / [contacts-v8|https://demoauthor.magnolia-cms.com/.magnolia/admincentral#app:contacts-v8:detail;/vvangogh:edit] or assets/dam-app, but you need to add internationalisation to these apps.

[STCOR-16]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: stripes-core (Library Management System)
Issue type: New Feature
Title: New setPluginPref function, analogous to setLocale and setBindings

Will allow the preferred plugin to be set immediately, when edited in *Settings -> Organization -> Preferred plugins*, rather than remaining as it is for the rest of the session, until the next login.

(This is how things work already when you change the prevailing locale or key-bindings.)

[OLMIS-829]
Benchmark: an issue from a software project's tracker (a bug report, improvement or task), done by a developer who works on that project; done when the issue is resolved.
Item text:
Project: OpenLMIS General (Healthcare)
Issue type: Story
Title: Configurable FTP or local file folder properties

As an implementor, I want to set up the transfer properties (either FTP or local folder) by facility so that I can transfer order files via FTP/local folder for external fulfillment.  In the end, the file will be consumed by an external ERP system. 

FTP or local folder credentials must be specified for each warehouse that has been named in a supply line, so that OpenLMIS knows where to route each approved order.
Additional details:

_Background taken from the Configuration Guide_
Each Supply Line we created in Step #8 includes a designated warehouse that will fill orders for a particular program. OpenLMIS relies on FTP data transfers to forward orders to these warehouse(s). Typically, there will be an FTP server associated with the ERP system used to manage the warehouse. FTP credentials must be specified for each warehouse that has been named in a supply line, so that OpenLMIS knows where to route each approved order.
In some cases, an organization may run multiple warehouses with a single ERP system

The FTP credentials must be still be specified for each warehouse, even if the FTP credentials are identical for each warehouse in this "shared" environment.  In other cases, an organization may run multiple warehouses with the same ERP system, but may set up individual file directories on their FTP server, for orders that are sent to the each of the warehouses. The FTP details upload supports this scenario.

*Acceptance Criteria for FTP*
* ability to set up FTP details for a facility/supplying depot:
** FTP server host,   
** FTP server port ,    
** FTP server authentication username,    
** FTP server authentication password,    
** FTP local folder path  
* the FTP details are tied to a facility by facility code

*Acceptance Criteria for Local folder*
* ability to set up local details for a facility/supplying depot:
** path to local directory,
* the local details are tied to a facility by facility code

[vals_29]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
What is the maximum dilutive impact in number of shares of Snapchat's outstanding convertible notes as of 12/31/2024?

[vals_27]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
What are Netflix's (NASDAQ: NFLX) Total Projected Material Cash Requirements for 2025?

[vals_06]
Benchmark: a financial analyst's research question about a public company, answered from its filings and web search with a calculator (e.g. compute a percent change in share repurchases, compare inventory days); done when the answer matches an expert's.
Item text:
Who is the CFO of Airbnb (NASDAQ: ABNB) as of April 07, 2025?

