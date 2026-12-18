import { rowTemplate, videoCardTemplate } from "./dom.js";
import { colorFor, formatSubs, videoIdFrom } from "./format.js";

export function setEmailChip(el, email) {
  if (email) {
    el.textContent = email;
    el.classList.remove("no-email");
  } else {
    el.textContent = "no email found";
    el.classList.add("no-email");
  }
}

export function buildChannelRow(lead) {
  const node = rowTemplate.content.cloneNode(true);
  const row = node.querySelector(".channel-row");
  row.href = lead.url;

  const avatar = node.querySelector(".avatar");
  avatar.textContent = (lead.channel || "?").trim().charAt(0).toUpperCase();
  avatar.style.background = colorFor(lead.channel || "");

  node.querySelector(".channel-name").textContent = lead.channel;
  node.querySelector(".subs-count").textContent = formatSubs(lead.subs || 0);

  const segmentEl = node.querySelector(".segment-badge");
  if (lead.segment) {
    segmentEl.textContent = lead.segment.replace(/_/g, " ");
  } else {
    segmentEl.remove();
  }

  node.querySelector(".found-by").textContent = lead.found_by ? `found via ${lead.found_by}` : "";
  setEmailChip(node.querySelector(".email-chip"), lead.email);

  const videoEl = node.querySelector(".video-link");
  if (lead.video_url) {
    const a = document.createElement("a");
    a.href = lead.video_url;
    a.target = "_blank";
    a.rel = "noopener";
    a.textContent = "source video";
    a.addEventListener("click", (e) => e.stopPropagation());
    videoEl.appendChild(a);
  } else {
    videoEl.remove();
  }

  return node;
}

export function buildVideoCard(lead) {
  const node = videoCardTemplate.content.cloneNode(true);
  const card = node.querySelector(".video-card");
  card.href = lead.video_url || lead.url;

  const videoId = videoIdFrom(lead.video_url);
  const thumbWrap = node.querySelector(".thumb-wrap");
  const img = node.querySelector(".thumb");
  const fallback = node.querySelector(".thumb-fallback");
  if (videoId) {
    img.src = `https://i.ytimg.com/vi/${videoId}/hqdefault.jpg`;
    img.addEventListener("error", () => {
      img.classList.add("hidden");
      thumbWrap.classList.add("no-thumb");
    });
    fallback.textContent = "No thumbnail";
  } else {
    img.classList.add("hidden");
    thumbWrap.classList.add("no-thumb");
    fallback.textContent = "No video for this lead";
  }

  const avatar = node.querySelector(".video-avatar");
  avatar.textContent = (lead.channel || "?").trim().charAt(0).toUpperCase();
  avatar.style.background = colorFor(lead.channel || "");

  const title = lead.video_title || (lead.found_by ? `"${lead.found_by}"` : lead.channel);
  node.querySelector(".video-title").textContent = title;
  node.querySelector(".video-channel-name").textContent = lead.channel;
  node.querySelector(".subs-count").textContent = formatSubs(lead.subs || 0);

  const segmentEl = node.querySelector(".segment-badge");
  if (lead.segment) {
    segmentEl.textContent = lead.segment.replace(/_/g, " ");
  } else {
    segmentEl.remove();
  }

  setEmailChip(node.querySelector(".email-chip"), lead.email);

  return node;
}
