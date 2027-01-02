import { createClient } from "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm";

const config = window.PORTAL_CONFIG || {};
const root = document.getElementById("student-overview");
if (root && config.supabaseUrl && config.supabasePublishableKey) {
  const supabase = createClient(config.supabaseUrl, config.supabasePublishableKey, {
    auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });
  const $ = id => document.getElementById(id);
  const modules = [
    [1,"Вступ до Data Engineering","Module_1_Data_Engineering_Basics"],
    [2,"Git та інструменти розробки","Module_2_Git_and_Development_Tools"],
    [3,"Основи Python","Module_3_Python"],
    [4,"Основи SQL","Module_4_SQL"],
    [5,"Python для роботи з даними","Module_5_Python_Data_Work"],
    [6,"PostgreSQL та моделювання даних","Module_6_PostgreSQL_Modeling"],
    [7,"Data Pipelines та ETL-процеси","Module_7_ETL_Pipelines"],
    [8,"Docker та контейнеризація","Module_8_Docker"],
    [9,"Big Data та Apache Spark","Module_9_Spark"],
    [10,"Data Quality та тестування","Module_10_Data_Quality"],
    [11,"Apache Airflow та оркестрація","Module_11_Airflow"],
    [12,"Підсумковий Data Engineering проєкт","Module_12_Final_Project"]
  ].map(([number,title,folder])=>({number,title,folder,indexPath:folder+"/index.html"}));
  let requestVersion = 0;

  const formatDate = value => {
    if (!value) return "Ще немає";
    const date = new Date(value);
    if (Number.isNaN(date.getTime())) return "Ще немає";
    return new Intl.DateTimeFormat("uk-UA",{day:"numeric",month:"short",year:"numeric"}).format(date);
  };
  const setText = (id,value) => { const el=$(id); if(el) el.textContent=value; };
  const hide = () => { root.classList.add("hidden"); };

  async function loadDashboard(user) {
    const version = ++requestVersion;
    if (!user) { hide(); return; }
    const [{data:profile,error:profileError},{data:records,error:progressError}] = await Promise.all([
      supabase.from("profiles").select("display_name,role,approval_status,created_at").eq("id",user.id).maybeSingle(),
      supabase.from("lesson_progress").select("lesson_id,status,last_activity_at,completed_at").eq("user_id",user.id)
    ]);
    if (version !== requestVersion) return;
    if (profileError || !profile || profile.role !== "student" || profile.approval_status !== "approved") {
      hide();
      return;
    }
    if (progressError) {
      root.classList.remove("hidden");
      const stats=document.querySelector(".student-stat-grid");
      if(stats) stats.classList.add("hidden");
      setText("student-profile-name",profile.display_name || "Студент");
      setText("student-profile-email",user.email || "");
      setText("student-profile-date","Навчання з "+formatDate(profile.created_at));
      setText("student-resume-title","Не вдалося завантажити прогрес");
      setText("student-resume-description","Онови сторінку. Якщо проблема повториться, звернися до ментора.");
      $("student-resume-link")?.classList.add("hidden");
      return;
    }

    document.querySelector(".student-stat-grid")?.classList.remove("hidden");
    const rows=records || [];
    const completed=rows.filter(row=>row.status==="completed").length;
    const inProgress=rows.filter(row=>row.status==="in_progress").length;
    const latest=[...rows].filter(row=>row.last_activity_at).sort((a,b)=>new Date(b.last_activity_at)-new Date(a.last_activity_at))[0];
    setText("student-profile-name",profile.display_name || "Студент");
    setText("student-profile-email",user.email || "");
    setText("student-profile-date","Навчання з "+formatDate(profile.created_at));
    setText("student-stat-completed",String(completed));
    setText("student-stat-progress",String(inProgress));
    setText("student-stat-last",latest ? formatDate(latest.last_activity_at) : "Ще немає");
    root.classList.remove("hidden");

    const link=$("student-resume-link");
    link.classList.add("hidden");
    setText("student-resume-title","Визначаємо наступний крок…");
    setText("student-resume-description","Перевіряємо доступний модуль.");
    try {
      const {data:{session}}=await supabase.auth.getSession();
      if (!session?.access_token || version!==requestVersion) return;
      const response=await fetch("https://de-mentor-gateway.data-engineering-mentor.workers.dev/access",{
        headers:{Authorization:"Bearer "+session.access_token},
        cache:"no-store"
      });
      if (!response.ok) throw new Error("access_check_failed");
      const access=await response.json();
      if (version!==requestVersion || access.role!=="student") return;
      const unlockedThrough=Math.max(1,Math.min(12,Number(access.unlockedThrough)||1));
      const latestInProgress=[...rows]
        .filter(row=>row.status==="in_progress" && row.lesson_id)
        .sort((a,b)=>new Date(b.last_activity_at||0)-new Date(a.last_activity_at||0))[0];
      const activeModule=latestInProgress
        ? modules.find(module=>latestInProgress.lesson_id.startsWith(module.folder+"/") && module.number<=unlockedThrough)
        : null;
      const nextModule=activeModule || modules.find(module=>module.number===unlockedThrough) || modules[0];
      setText("student-resume-title",nextModule.title);
      setText("student-resume-description",activeModule
        ? "Ти вже розпочав цей модуль. Продовжуй із матеріалів, над якими працював востаннє."
        : completed===0
          ? "Почни з першого доступного модуля. Прогрес автоматично зберігатиметься у твоєму акаунті."
          : "Цей модуль доступний для продовження. Попередні результати вже збережено.");
      link.href="./protected-module.html?path="+encodeURIComponent(nextModule.indexPath);
      link.classList.remove("hidden");
    } catch {
      setText("student-resume-title","Не вдалося перевірити доступ");
      setText("student-resume-description","Онови сторінку, щоб повторити перевірку доступного модуля.");
    }
  }

  supabase.auth.onAuthStateChange((_event,session)=>{
    setTimeout(()=>loadDashboard(session?.user || null),0);
  });
  supabase.auth.getSession().then(({data:{session}})=>loadDashboard(session?.user || null));
}
