/* Pioneer Daily frontend: Pi sign-in, today's lesson, quiz, streak.
 *
 * Pi sign-in states: signed out, signing in, signed in (verified by
 * the server), signed in (Pi could not confirm it just now), failed.
 * The access token lives only in this page's memory: it is never
 * stored in localStorage, never logged, and cleared on sign-out.
 * Reading today's lesson works without signing in. Submitting the
 * quiz and reading the streak need a verified sign-in.
 */

(function () {
  "use strict";

  function esc(text) {
    return String(text == null ? "" : text)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function el(id) { return document.getElementById(id); }

  async function postJSON(path, body, withAuth) {
    var headers = { "Content-Type": "application/json" };
    if (withAuth && accessToken) {
      headers["Authorization"] = "Bearer " + accessToken;
    }
    var reply = await fetch(path, {
      method: "POST",
      headers: headers,
      body: JSON.stringify(body),
    });
    var data = await reply.json().catch(function () { return {}; });
    if (!reply.ok) {
      var err = new Error(data.detail || data.error || ("Request failed: " + reply.status));
      err.status = reply.status;
      throw err;
    }
    return data;
  }

  async function getJSON(path, withAuth) {
    var headers = {};
    if (withAuth && accessToken) {
      headers["Authorization"] = "Bearer " + accessToken;
    }
    var reply = await fetch(path, { headers: headers });
    var data = await reply.json().catch(function () { return {}; });
    if (!reply.ok) {
      var err = new Error(data.detail || data.error || ("Request failed: " + reply.status));
      err.status = reply.status;
      throw err;
    }
    return data;
  }

  /* ---------------------------------------------------------------- */
  /* Pi sign-in                                                        */
  /* ---------------------------------------------------------------- */

  var signinButton = el("signin-button");
  var signinStatus = el("signin-status");
  var signinNote = el("signin-note");
  var streakText = el("streak-text");

  var piSdkAvailable = typeof window.Pi !== "undefined";
  var sdkReady = false;
  var accessToken = null;
  var signedInUsername = null;

  function setSigninState(state, username) {
    signinStatus.classList.remove("ok", "warn", "err");
    if (state === "signed-out") {
      signinStatus.textContent = "Not signed in.";
      signinButton.textContent = "Sign in with Pi";
      signinButton.disabled = false;
      signinNote.hidden = true;
      signinNote.textContent = "";
    } else if (state === "signing-in") {
      signinStatus.textContent = "Signing in with Pi…";
      signinButton.textContent = "Signing in…";
      signinButton.disabled = true;
      signinNote.hidden = true;
    } else if (state === "signed-in") {
      signinStatus.classList.add("ok");
      signinStatus.textContent = "Signed in as @" + username + " — confirmed by Pi.";
      signinButton.textContent = "Sign out of this app";
      signinButton.disabled = false;
      signinNote.hidden = false;
      signinNote.textContent =
        "Signing out only clears the sign-in on this page. It does not sign you out of Pi itself.";
    } else if (state === "signed-in-unverified") {
      signinStatus.classList.add("warn");
      signinStatus.textContent =
        "Signed in as @" + username +
        ", but Pi could not confirm it just now. You can keep reading the lesson; the quiz needs a confirmed sign-in.";
      signinButton.textContent = "Check again";
      signinButton.disabled = false;
      signinNote.hidden = true;
    } else if (state === "failed") {
      signinStatus.classList.add("err");
      signinStatus.textContent = "Sign-in did not work. Please try again.";
      signinButton.textContent = "Try signing in again";
      signinButton.disabled = false;
      signinNote.hidden = true;
    } else if (state === "unavailable") {
      signinStatus.textContent =
        "Pi sign-in is not available here. Open this app in the Pi Sandbox or Pi Browser to sign in. Reading today's lesson still works.";
      signinButton.textContent = "Sign in with Pi";
      signinButton.disabled = false;
      signinNote.hidden = true;
    }
  }

  function isSandbox() {
    /* The Staging (Testnet) app runs inside the Pi Sandbox iframe;
     * the Production (Mainnet) app runs top level in Pi Browser.
     * The SDK must be told which one it is, or sign-in never
     * completes. A cross-origin frame read throws, which itself
     * means we are inside the Sandbox iframe. A real phone in Pi
     * Browser does not always report the iframe the same way a
     * desktop browser does, so also check the referrer and the
     * ancestor origins for sandbox.minepi.com. */
    try {
      if (window.self !== window.top) return true;
    } catch (e) {
      return true;
    }
    try {
      if (document.referrer && document.referrer.indexOf("sandbox.minepi.com") !== -1) return true;
    } catch (e) { /* ignore */ }
    try {
      var origins = window.location.ancestorOrigins;
      if (origins) {
        for (var i = 0; i < origins.length; i++) {
          if (origins[i].indexOf("sandbox.minepi.com") !== -1) return true;
        }
      }
    } catch (e) { /* ignore */ }
    return false;
  }

  function onIncompletePaymentFound(payment) {
    /* Pioneer Daily takes no payments, so there is nothing to finish.
     * The callback must exist: Pi.authenticate calls it when an earlier
     * payment was interrupted. Say so plainly instead of failing. */
    signinNote.hidden = false;
    signinNote.textContent =
      "You have an unfinished payment from an earlier visit. Pioneer Daily does not take payments, so there is nothing to finish here.";
    if (payment && payment.identifier) {
      console.info("Incomplete Pi payment found (not actionable):", payment.identifier);
    }
  }

  function initPiSdk() {
    if (!piSdkAvailable) {
      setSigninState("unavailable");
      return;
    }
    try {
      /* Staging (Testnet) app, so sandbox mode is on. Production apps
       * call Pi.init with sandbox: false. */
      window.Pi.init({ version: "2.0", sandbox: isSandbox() });
      sdkReady = true;
      setSigninState("signed-out");
    } catch (err) {
      console.error("Pi.init failed:", err);
      setSigninState("unavailable");
    }
  }

  async function loadStreak() {
    if (!accessToken) {
      streakText.textContent = "Sign in with Pi to track your streak.";
      return;
    }
    try {
      var data = await getJSON("/streak", true);
      var last = data.last_completed
        ? " Last day done: " + data.last_completed + "."
        : "";
      streakText.textContent =
        "Streak: " + data.streak + " day" + (data.streak === 1 ? "" : "s") +
        " in a row. Total days done: " + data.total_days + "." + last;
    } catch (err) {
      streakText.textContent = "Could not load your streak just now. Please try again.";
    }
  }

  async function signInWithPi() {
    if (signedInUsername) {
      /* Sign out of this app only: drop the token and the name. */
      accessToken = null;
      signedInUsername = null;
      setSigninState("signed-out");
      loadStreak();
      return;
    }
    if (!piSdkAvailable || !sdkReady) {
      setSigninState("unavailable");
      return;
    }
    setSigninState("signing-in");
    var auth;
    try {
      /* Only the username scope: this app takes no payments and has
       * no wallet, so it never asks for the payments scope. The
       * sign-in must not hang silently: if Pi does not answer in 30
       * seconds, say so plainly instead of spinning forever. */
      auth = await Promise.race([
        window.Pi.authenticate(["username"], onIncompletePaymentFound),
        new Promise(function (_, reject) {
          setTimeout(function () {
            reject(new Error("Pi did not answer. Open this page inside Pi Browser, from the Sandbox link, and try again."));
          }, 30000);
        })
      ]);
    } catch (err) {
      console.error("Pi.authenticate failed:", err);
      setSigninState("failed");
      return;
    }
    if (!auth || !auth.user || !auth.user.username || !auth.accessToken) {
      setSigninState("failed");
      return;
    }
    accessToken = auth.accessToken;
    /* The username the SDK returns is for display only. The server
     * confirms it against the Pi Platform API before we call the
     * sign-in verified. */
    try {
      var verified = await postJSON("/pi/verify", {
        access_token: auth.accessToken,
      });
      signedInUsername = verified.username;
      setSigninState("signed-in", verified.username);
      loadStreak();
    } catch (err) {
      if (err.status === 401) {
        accessToken = null;
        setSigninState("failed");
      } else {
        /* The Pi service did not answer (502) or the request failed.
         * Show the SDK username as unverified, with a way to retry. */
        signedInUsername = auth.user.username;
        setSigninState("signed-in-unverified", auth.user.username);
      }
    }
  }

  signinButton.addEventListener("click", signInWithPi);
  initPiSdk();

  /* ---------------------------------------------------------------- */
  /* Today's lesson and quiz                                           */
  /* ---------------------------------------------------------------- */

  var currentLang = "en";
  var currentLesson = null;
  var lessonCard = el("lesson-card");
  var quizQuestions = el("quiz-questions");
  var quizForm = el("quiz-form");
  var quizResult = el("quiz-result");
  var quizSubmit = el("quiz-submit");

  async function loadLesson(lang) {
    currentLang = lang;
    lessonCard.innerHTML = "<p>Loading today's lesson…</p>";
    quizQuestions.innerHTML = "";
    quizResult.hidden = true;
    quizResult.innerHTML = "";
    try {
      var data = await getJSON("/lesson/today?lang=" + encodeURIComponent(lang), false);
      currentLesson = data;
      var source = data.source
        ? '<p class="meta">Source: <a href="' + esc(data.source) + '" target="_blank" rel="noopener">' + esc(data.source) + "</a></p>"
        : "";
      lessonCard.innerHTML =
        '<p class="meta">Day ' + esc(data.day) + " of 14 · " + esc(data.topic) + " · " + esc(data.date) + "</p>" +
        "<h3>" + esc(data.title) + "</h3>" +
        '<p class="lesson-text">' + esc(data.text) + "</p>" +
        source;
      quizQuestions.innerHTML = data.questions.map(function (item, qi) {
        var options = item.options.map(function (opt, oi) {
          return '<label class="option"><input type="radio" name="q' + qi +
            '" value="' + oi + '" required> ' + esc(opt) + "</label>";
        }).join("");
        return '<fieldset class="question"><legend>' + esc(item.q) + "</legend>" + options + "</fieldset>";
      }).join("");
    } catch (err) {
      lessonCard.innerHTML = "<p class=\"error\">Today's lesson could not load just now. Please try again in a bit.</p>";
    }
  }

  document.querySelectorAll(".lang-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      document.querySelectorAll(".lang-btn").forEach(function (b) {
        b.classList.remove("active");
      });
      btn.classList.add("active");
      loadLesson(btn.dataset.lang);
    });
  });

  quizForm.addEventListener("submit", async function (event) {
    event.preventDefault();
    if (!currentLesson) return;
    if (!accessToken) {
      quizResult.hidden = false;
      quizResult.innerHTML = "<p class=\"error\">Sign in with Pi first, so your score counts toward your streak.</p>";
      return;
    }
    var answers = [];
    var missing = false;
    currentLesson.questions.forEach(function (_, qi) {
      var picked = quizForm.querySelector('input[name="q' + qi + '"]:checked');
      if (!picked) { missing = true; return; }
      answers.push(parseInt(picked.value, 10));
    });
    if (missing || answers.length !== currentLesson.questions.length) {
      quizResult.hidden = false;
      quizResult.innerHTML = "<p class=\"error\">Answer all 3 questions first.</p>";
      return;
    }
    quizSubmit.disabled = true;
    quizSubmit.setAttribute("aria-busy", "true");
    quizResult.hidden = false;
    quizResult.innerHTML = "<p>Checking your answers…</p>";
    try {
      var data = await postJSON("/quiz/submit", {
        lesson_id: currentLesson.id,
        answers: answers,
        lang: currentLang,
        access_token: accessToken,
      }, false);
      var marks = data.correct.map(function (ok, i) {
        return "<li>Question " + (i + 1) + ": " + (ok ? "correct" : "not quite") + "</li>";
      }).join("");
      quizResult.innerHTML =
        '<p class="score">You scored ' + esc(data.score) + " out of " + esc(data.total) + ".</p>" +
        "<ul>" + marks + "</ul>" +
        '<p class="meta">Streak: ' + esc(data.streak) + " day" + (data.streak === 1 ? "" : "s") +
        " in a row · Total days done: " + esc(data.total_days) + ".</p>";
      loadStreak();
    } catch (err) {
      quizResult.innerHTML =
        '<p class="error">The quiz could not be scored just now. Please try again.</p>';
    } finally {
      quizSubmit.disabled = false;
      quizSubmit.removeAttribute("aria-busy");
    }
  });

  loadLesson("en");
})();
