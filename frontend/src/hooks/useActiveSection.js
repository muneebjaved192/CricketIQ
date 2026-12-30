import { useEffect, useState } from "react";

export function useActiveSection(ids, ready) {
  const [active, setActive] = useState(ids[0]);

  useEffect(() => {
    if (!ready) return undefined;

    const update = () => {
      const marker = 140;
      const atEnd = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4;
      const passed = ids.filter((id) => {
        const element = document.getElementById(id);
        return element && element.getBoundingClientRect().top <= marker;
      });

      setActive((atEnd ? ids.at(-1) : passed.at(-1)) ?? ids[0]);
    };

    update();
    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);

    return () => {
      window.removeEventListener("scroll", update);
      window.removeEventListener("resize", update);
    };
  }, [ids, ready]);

  return active;
}
