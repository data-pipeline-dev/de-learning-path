import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";
const config=window.PORTAL_CONFIG||{};
const $=id=>document.getElementById(id);
const notice=$("notice"),report=$("report"),summary=$("summary"),activityChart=$("activity-chart"),activityEmpty=$("activity-empty"),timeline=$("timeline"),moduleList=$("module-list");
const COURSE_MODULES = [
  {number:1,title:"Вступ до Data Engineering",folder:"Module_1_Data_Engineering_Basics",lessons:[
    ["Теорія 1.1", "theory.html", false],
    ["Практичний кейс","practical_case_task.html"],["Самоперевірка","module1_self_check_explained.html"],["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:2,title:"Git та інструменти розробки",folder:"Module_2_Git_and_Development_Tools",lessons:[
    ["Теорія 2.1", "lessons/2-1.html", false],
    ["Теорія 2.2", "lessons/2-2.html", false],
    ["Теорія 2.3", "lessons/2-3.html", false],
    ["Теорія 2.4", "lessons/2-4.html", false],
    ["Теорія 2.5", "lessons/2-5.html", false],
    ["Теорія 2.6", "lessons/2-6.html", false],
    ["2.1 · Основи контролю версій","Lesson_2_1_Git_History/index.html"],["2.2 · Основні команди Git","Lesson_2_2_Git_Commands/index.html"],
    ["2.3 · Робота з гілками","Lesson_2_3_Git_Branches/index.html"],["Merge Conflicts","Lesson_2_3_Merge_Conflicts/index.html"],
    ["Pull Requests","Lesson_2_3_Pull_Requests/index.html"],["2.4 · Організація Python-проєктів","Lesson_2_4_Repository_Organization/index.html"],
    ["2.5 · Робота з терміналом","Lesson_2_5_Terminal/index.html"],["2.6 · Віртуальні середовища Python","Lesson_2_6_Python_Virtual_Environments/index.html"],
    ["Практична лабораторія","Practice_Lab/index.html"],["Підсумковий проєкт","Final_Project/index.html"]]},
  {number:3,title:"Основи Python",folder:"Module_3_Python",lessons:[
    ["Теорія 3.1", "lessons/3-1.html", false],
    ["Теорія 3.2", "lessons/3-2.html", false],
    ["Теорія 3.3", "lessons/3-3.html", false],
    ["Теорія 3.4", "lessons/3-4.html", false],
    ["Теорія 3.5", "lessons/3-5.html", false],
    ["Теорія 3.6", "lessons/3-6.html", false],
    ["Теорія 3.7", "lessons/3-7.html", false],
    ["Теорія 3.8", "lessons/3-8.html", false],
    ["Теорія 3.9", "lessons/3-9.html", false],
    ["Теорія 3.10", "lessons/3-10.html", false],
    ["Теорія 3.11", "lessons/3-11.html", false],
    ["Теорія 3.12", "lessons/3-12.html", false],
    ["Теорія 3.13", "lessons/3-13.html", false],
    ...["intro_python","variables_types","operators_expressions","conditionals","loops","lists_tuples","dicts_sets","functions","strings_dates","files","exceptions","modules_environment","pandas"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:4,title:"Основи SQL",folder:"Module_4_SQL",lessons:[
    ["Теорія 4.1", "lessons/4-1.html", false],
    ["Теорія 4.2", "lessons/4-2.html", false],
    ["Теорія 4.3", "lessons/4-3.html", false],
    ["Теорія 4.4", "lessons/4-4.html", false],
    ["Теорія 4.5", "lessons/4-5.html", false],
    ["Теорія 4.6", "lessons/4-6.html", false],
    ["Теорія 4.7", "lessons/4-7.html", false],
    ["Теорія 4.8", "lessons/4-8.html", false],
    ...["03_selection_1","04_selection_2","05_data_manipulation","06_advanced_sql","07_databases_tables"].map((slug,i)=>["Урок "+(i+3),slug+"_task.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"],["Підсумковий проєкт","Final_Project/index.html"]]},
  {number:5,title:"Python для роботи з даними",folder:"Module_5_Python_Data_Work",lessons:[
    ["Теорія 5.1", "lessons/5-1.html", false],
    ["Теорія 5.2", "lessons/5-2.html", false],
    ["Теорія 5.3", "lessons/5-3.html", false],
    ["Теорія 5.4", "lessons/5-4.html", false],
    ["Теорія 5.5", "lessons/5-5.html", false],
    ["Теорія 5.6", "lessons/5-6.html", false],
    ["Теорія 5.7", "lessons/5-7.html", false],
    ...["files","datetime","regex","api","pandas","data_cleaning","logging"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"],["Підсумковий проєкт","Final_Project/index.html"]]},
  {number:6,title:"PostgreSQL та моделювання даних",folder:"Module_6_PostgreSQL_Modeling",lessons:[
    ["Теорія 6.1", "lessons/6-1.html", false],
    ["Теорія 6.2", "lessons/6-2.html", false],
    ["Теорія 6.3", "lessons/6-3.html", false],
    ["Теорія 6.4", "lessons/6-4.html", false],
    ["Теорія 6.5", "lessons/6-5.html", false],
    ["Теорія 6.6", "lessons/6-6.html", false],
    ...["postgresql","relationships","normalization","indexes_transactions","query_optimization","analytical_model"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:7,title:"Data Pipelines та ETL-процеси",folder:"Module_7_ETL_Pipelines",lessons:[
    ["Теорія 7.1", "lessons/7-1.html", false],
    ["Теорія 7.2", "lessons/7-2.html", false],
    ["Теорія 7.3", "lessons/7-3.html", false],
    ["Теорія 7.4", "lessons/7-4.html", false],
    ["Теорія 7.5", "lessons/7-5.html", false],
    ["Теорія 7.6", "lessons/7-6.html", false],
    ["Теорія 7.7", "lessons/7-7.html", false],
    ...["pipeline_basics","etl_elt","extract","transform","load","reliability","first_etl_project"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:8,title:"Docker та контейнеризація",folder:"Module_8_Docker",lessons:[
    ["Теорія 8.1", "lessons/8-1.html", false],
    ["Теорія 8.2", "lessons/8-2.html", false],
    ["Теорія 8.3", "lessons/8-3.html", false],
    ["Теорія 8.4", "lessons/8-4.html", false],
    ["Теорія 8.5", "lessons/8-5.html", false],
    ["Теорія 8.6", "lessons/8-6.html", false],
    ["Теорія 8.7", "lessons/8-7.html", false],
    ...["containerization","docker_basics","docker_commands","dockerfile","volumes_networks","compose","docker_etl_project"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:9,title:"Big Data та Apache Spark",folder:"Module_9_Spark",lessons:[
    ["Теорія 9.1", "lessons/9-1.html", false],
    ["Теорія 9.2", "lessons/9-2.html", false],
    ["Теорія 9.3", "lessons/9-3.html", false],
    ["Теорія 9.4", "lessons/9-4.html", false],
    ["Теорія 9.5", "lessons/9-5.html", false],
    ["Теорія 9.6", "lessons/9-6.html", false],
    ["Теорія 9.7", "lessons/9-7.html", false],
    ["Теорія 9.8", "lessons/9-8.html", false],
    ...Array.from({length:8},(_,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_spark_homework.html"]),["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:10,title:"Data Quality та тестування",folder:"Module_10_Data_Quality",lessons:[
    ["Теорія 10.1", "lessons/10-1.html", false],
    ["Теорія 10.2", "lessons/10-2.html", false],
    ["Теорія 10.3", "lessons/10-3.html", false],
    ["Теорія 10.4", "lessons/10-4.html", false],
    ["Теорія 10.5", "lessons/10-5.html", false],
    ...["quality","validation","pytest","etl_tests","logging"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:11,title:"Apache Airflow та оркестрація",folder:"Module_11_Airflow",lessons:[
    ["Теорія 11.1", "lessons/11-1.html", false],
    ["Теорія 11.2", "lessons/11-2.html", false],
    ["Теорія 11.3", "lessons/11-3.html", false],
    ["Теорія 11.4", "lessons/11-4.html", false],
    ["Теорія 11.5", "lessons/11-5.html", false],
    ["Теорія 11.6", "lessons/11-6.html", false],
    ["Теорія 11.7", "lessons/11-7.html", false],
    ["Теорія 11.8", "lessons/11-8.html", false],
    ...["orchestration","architecture","dag","schedule","features","errors","integration","airflow_docker"].map((slug,i)=>["Урок "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"]),
    ["Практична лабораторія","Practice_Lab/index.html"]]},
  {number:12,title:"Підсумковий Data Engineering проєкт",folder:"Module_12_Final_Project",lessons:[
    ["Теорія 12.1", "lessons/theory-12-1.html", false],
    ["Теорія 12.2", "lessons/theory-12-2.html", false],
    ["Теорія 12.3", "lessons/theory-12-3.html", false],
    ["Теорія 12.4", "lessons/theory-12-4.html", false],
    ["Теорія 12.5", "lessons/theory-12-5.html", false],
    ["Теорія 12.6", "lessons/theory-12-6.html", false],
    ["Теорія 12.7", "lessons/theory-12-7.html", false],
    ...["planning","extract","transform","quality","airflow","docker","documentation"].map((slug,i)=>["Етап "+(i+1),String(i+1).padStart(2,"0")+"_"+slug+"_homework.html"])]}
 ].map(module=>({...module,paths:module.lessons.map(([,file])=>module.folder+"/"+file),requiredPaths:module.lessons.filter(([, ,required])=>required!==false).map(([,file])=>module.folder+"/"+file)}));

function dateLabel(value,withTime=true){if(!value)return "—";const d=new Date(value);return Number.isNaN(d.getTime())?"—":new Intl.DateTimeFormat("uk-UA",withTime?{dateStyle:"medium",timeStyle:"short"}:{dateStyle:"medium"}).format(d)}
function addSummary(label,value,note=""){const card=document.createElement("article");card.className="summary-card";const l=document.createElement("span");l.textContent=label;const v=document.createElement("strong");v.textContent=value;card.append(l,v);if(note){const n=document.createElement("small");n.textContent=note;card.append(n)}summary.append(card)}
function buildActivity(rows){const days=new Map();for(const r of rows){for(const [type,date] of [["started",r.started_at],["completed",r.completed_at]])if(date){const key=new Date(date).toISOString().slice(0,10);if(!days.has(key))days.set(key,{started:0,completed:0});days.get(key)[type]++}}const ordered=[...days.entries()].sort((a,b)=>a[0].localeCompare(b[0]));if(!ordered.length){activityEmpty.classList.remove("hidden");return}const max=Math.max(1,...ordered.map(([,v])=>Math.max(v.started,v.completed)));for(const [day,c] of ordered){const row=document.createElement("div");row.className="activity-day";const date=document.createElement("span");date.className="activity-date";date.textContent=dateLabel(day+"T12:00:00",false);const bars=document.createElement("div");bars.className="activity-bars";for(const type of ["started","completed"]){const bar=document.createElement("div");bar.className="activity-bar"+(type==="completed"?" completed":"");bar.style.width=c[type]?Math.max(2,c[type]/max*100)+"%":"0%";bar.title=(type==="started"?"Розпочато: ":"Завершено: ")+c[type];bars.append(bar)}const count=document.createElement("span");count.className="activity-count";count.textContent="+"+c.started+" / ✓"+c.completed;row.append(date,bars,count);activityChart.append(row)}const legend=document.createElement("div");legend.className="chart-legend";const a=document.createElement("span"),b=document.createElement("span");a.innerHTML='<i class="legend-dot"></i>Розпочато';b.innerHTML='<i class="legend-dot completed"></i>Завершено';legend.append(a,b);activityChart.append(legend)}
function buildTimeline(rows){const events=[];for(const r of rows){const m=COURSE_MODULES.find(x=>x.paths.includes(r.lesson_id)),i=m?m.paths.indexOf(r.lesson_id):-1,label=m&&i>=0?m.lessons[i][0]:r.lesson_id;if(r.started_at)events.push({date:r.started_at,type:"started",label,module:m?.title||""});if(r.completed_at)events.push({date:r.completed_at,type:"completed",label,module:m?.title||""})}events.sort((a,b)=>new Date(b.date)-new Date(a.date));if(!events.length){const e=document.createElement("div");e.className="muted-empty";e.textContent="Історія з’явиться після початку навчання.";timeline.append(e);return}for(const e of events){const item=document.createElement("div");item.className="timeline-item";const date=document.createElement("div");date.className="timeline-date";date.textContent=dateLabel(e.date);const copy=document.createElement("div");copy.className="timeline-event";const tag=document.createElement("span");tag.className="event-tag"+(e.type==="started"?" started":"");tag.textContent=e.type==="started"?"Початок":"Завершено";const title=document.createElement("strong");title.textContent=e.label;const mod=document.createElement("span");mod.textContent=" · "+e.module;copy.append(tag,title,mod);item.append(date,copy);timeline.append(item)}}
function buildModules(rows){const records=new Map(rows.map(r=>[r.lesson_id,r]));for(const m of COURSE_MODULES){const done=m.paths.filter(p=>records.get(p)?.status==="completed").length;const card=document.createElement("section");card.className="module-card";const head=document.createElement("div");head.className="module-head";const title=document.createElement("strong");title.textContent="Модуль "+m.number+". "+m.title;const count=document.createElement("span");count.textContent=done+" / "+m.paths.length+" завершено";head.append(title,count);const progress=document.createElement("div");progress.className="module-progress";const fill=document.createElement("span");fill.style.width=done/m.paths.length*100+"%";progress.append(fill);const list=document.createElement("div");list.className="material-list";m.lessons.forEach(([label],i)=>{const path=m.paths[i],r=records.get(path),status=r?.status==="completed"?"completed":r?"in_progress":"not_started";const row=document.createElement("div");row.className="material-row";const main=document.createElement("div"),name=document.createElement("div");name.className="material-name";name.textContent=label;main.append(name);if(r){const dates=document.createElement("div");dates.className="material-dates";dates.textContent="Початок: "+dateLabel(r.started_at)+" · Завершення: "+dateLabel(r.completed_at)+" · Остання активність: "+dateLabel(r.last_activity_at);main.append(dates)}if(status!=="completed"){const link=document.createElement("a");link.className="material-link";link.href="./protected-module.html?path="+encodeURIComponent(path);link.textContent="Відкрити матеріал →";main.append(link)}const badge=document.createElement("span");badge.className="material-status "+status;badge.textContent=status==="completed"?"Завершено":status==="in_progress"?"У процесі":"Не розпочато";row.append(main,badge);list.append(row)});card.append(head,progress,list);moduleList.append(card)}}
async function init(){const studentId=new URLSearchParams(location.search).get("student_id");if(!studentId){notice.textContent="Не вказано студента для перегляду.";notice.classList.add("error");return}if(!config.supabaseUrl||!config.supabasePublishableKey){notice.textContent="Не налаштовано підключення до Supabase.";notice.classList.add("error");return}const supabase=createClient(config.supabaseUrl,config.supabasePublishableKey,{auth:{persistSession:true,autoRefreshToken:true,detectSessionInUrl:true}});const {data:{user},error:userError}=await supabase.auth.getUser();if(userError||!user){location.replace("./account.html");return}const {data:mentor,error:mentorError}=await supabase.from("profiles").select("role,approval_status").eq("id",user.id).maybeSingle();if(mentorError||!mentor||mentor.role!=="mentor"||mentor.approval_status!=="approved"){notice.textContent="Доступ заборонено. Потрібен підтверджений обліковий запис ментора.";notice.classList.add("error");return}const {data:student,error:studentError}=await supabase.from("profiles").select("id,display_name,email,approval_status,created_at").eq("id",studentId).eq("role","student").maybeSingle();if(studentError||!student||student.approval_status!=="approved"){notice.textContent="Схваленого студента не знайдено або доступ до звіту обмежено.";notice.classList.add("error");return}const {data:rows,error}=await supabase.from("lesson_progress").select("lesson_id,status,started_at,last_activity_at,completed_at").eq("user_id",studentId);if(error){notice.textContent="Не вдалося завантажити історію прогресу.";notice.classList.add("error");return}const records=rows||[],total=COURSE_MODULES.reduce((s,m)=>s+m.paths.length,0),done=COURSE_MODULES.reduce((s,m)=>s+m.paths.filter(p=>records.find(r=>r.lesson_id===p)?.status==="completed").length,0),started=COURSE_MODULES.reduce((s,m)=>s+m.paths.filter(p=>records.some(r=>r.lesson_id===p)).length,0),percent=total?Math.round(done/total*100):0,latest=records.map(r=>r.last_activity_at).filter(Boolean).sort((a,b)=>new Date(b)-new Date(a))[0];$("student-name").textContent=student.display_name||"Студент";$("student-email").textContent=(student.email||"Email не вказано")+" · Реєстрація: "+dateLabel(student.created_at,false);addSummary("Загальний прогрес",percent+"%",done+" із "+total+" матеріалів завершено");addSummary("Завершено",String(done),"Навчальних матеріалів");addSummary("Розпочато",String(started),"Матеріалів із записом прогресу");addSummary("Остання активність",latest?dateLabel(latest,false):"—",latest?dateLabel(latest):"Активності ще немає");buildActivity(records);buildTimeline(records);buildModules(records);notice.classList.add("hidden");report.classList.remove("hidden")}
init();
