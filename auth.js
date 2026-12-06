/* GitHub OAuth + per-learner progress sync. Supabase RLS protects the table. */
(() => {
  const supaUrl = window.ACADEMY_SUPABASE_URL || "";
  const supaKey = window.ACADEMY_SUPABASE_ANON_KEY || "";
  const authButton = document.getElementById("authButton");
  const signOutButton = document.getElementById("signOutButton");
  const userBadge = document.getElementById("userBadge");
  if (!authButton || !signOutButton || !userBadge) return;

  let client = null;
  let currentUser = null;
  let syncing = false;

  function setIdentity() {
    if (currentUser) {
      const label = currentUser.user_metadata?.user_name ||
        currentUser.user_metadata?.preferred_username ||
        currentUser.email || "Learner";
      userBadge.textContent = "Signed in · " + label;
      authButton.classList.add("hide");
      signOutButton.classList.remove("hide");
    } else {
      userBadge.textContent = client ? "Guest progress" : "Guest progress · sign-in setup required";
      authButton.classList.remove("hide");
      signOutButton.classList.add("hide");
    }
  }

  async function saveProgress() {
    localStorage.setItem("academyDone", JSON.stringify(done));
    progress();
    if (!client || !currentUser || syncing) return;
    const { error } = await client.from("learner_progress").upsert({
      user_id: currentUser.id,
      completed_modules: done,
      updated_at: new Date().toISOString()
    }, { onConflict: "user_id" });
    if (error) {
      console.error("Academy progress sync failed:", error);
      userBadge.textContent = "Signed in · sync error";
    }
  }
  window.academyPersistProgress = saveProgress;

  async function loadProgress() {
    if (!client || !currentUser) return;
    syncing = true;
    const localDone = [...done];
    const { data, error } = await client.from("learner_progress")
      .select("completed_modules")
      .eq("user_id", currentUser.id)
      .maybeSingle();
    if (error) {
      console.error("Could not load Academy progress:", error);
      userBadge.textContent = "Signed in · progress unavailable";
      syncing = false;
      return;
    }
    const remoteDone = Array.isArray(data?.completed_modules) ? data.completed_modules : [];
    done = [...new Set([...remoteDone, ...localDone])]
      .filter(n => Number.isInteger(n) && n >= 0 && n < modules.length)
      .sort((a,b) => a-b);
    localStorage.setItem("academyDone", JSON.stringify(done));
    syncing = false;
    await saveProgress();
    if (typeof current !== "undefined" && current >= 0) lesson(current);
    else home();
  }

  async function initialize() {
    if (!supaUrl || !supaKey || !window.supabase?.createClient) {
      setIdentity();
      authButton.title = "Configure Supabase using SETUP_AUTH.md";
      return;
    }
    client = window.supabase.createClient(supaUrl, supaKey);
    const { data, error } = await client.auth.getSession();
    if (error) console.error("Supabase session check failed:", error);
    currentUser = data?.session?.user || null;
    setIdentity();
    if (currentUser) await loadProgress();
    client.auth.onAuthStateChange((_event, session) => {
      currentUser = session?.user || null;
      setIdentity();
      if (currentUser) queueMicrotask(() => loadProgress());
    });
  }

  authButton.addEventListener("click", async () => {
    if (!client) {
      alert("GitHub sign-in is not configured. Follow SETUP_AUTH.md, create a Supabase project, and add its URL and publishable key to supabase-config.js.");
      return;
    }
    const { error } = await client.auth.signInWithOAuth({
      provider: "github",
      options: { redirectTo: window.location.href.split("#")[0] }
    });
    if (error) alert("GitHub sign-in failed: " + error.message);
  });

  signOutButton.addEventListener("click", async () => {
    if (!client) return;
    const { error } = await client.auth.signOut();
    if (error) alert("Sign-out failed: " + error.message);
    currentUser = null;
    setIdentity();
  });

  initialize();
})();
