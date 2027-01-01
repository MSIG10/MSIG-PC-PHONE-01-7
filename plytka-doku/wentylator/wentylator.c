/* Wentylator stoi, gdy radiator i procesor są chłodne. Zatrzymanie to 0% PWM: Noctua NF-A8 5V PWM staje przy 0%.
   Gdy sterownik nie działa, linia PWM wisi i wentylator kręci się na pełnych obrotach. */
#include "wentylator.h"
#define T_START   38.0f   /* radiator: włącz */
#define T_STOP    33.0f   /* radiator: wyłącz */
#define T_PELNE   52.0f   /* radiator: 100% */
#define CPU_START 75.0f   /* procesor: włącz */
#define CPU_STOP  60.0f
#define CPU_PELNE 95.0f
#define PWM_MIN   0.25f   /* poniżej 20% producent nie podaje obrotów */
#define CZAS_MIN  60u     /* najkrótsza praca i najkrótszy postój, s */
#define ROZRUCH   2u      /* pełne obroty na start, s */
static float rampa(float t, float a, float b) { float x = (t - a) / (b - a); return x < 0 ? 0 : x > 1 ? 1 : x; }
void went_start(went_stan *s) { s->kreci = 0; s->czas = CZAS_MIN; s->bez_obrotow = 0; s->awaria = 0; s->pwm = 0; }
float went_krok(went_stan *s, const went_we *we) {
  s->czas++;
  if (!we->ntc_ok) { s->kreci = 1; return s->pwm = 1.0f; }            /* bez czujnika zawsze pełne obroty */
  int cieplo  = we->t_radiator >= T_START || (we->system_ok && we->t_procesor >= CPU_START);
  int chlodno = we->t_radiator <= T_STOP && (!we->system_ok || we->t_procesor <= CPU_STOP);
  int goraco  = we->t_radiator >= T_START + 5 || (we->system_ok && we->t_procesor >= CPU_START + 10);
  if (!s->kreci && cieplo && (s->czas >= CZAS_MIN || goraco)) { s->kreci = 1; s->czas = 0; s->bez_obrotow = 0; }
  else if (s->kreci && chlodno && s->czas >= CZAS_MIN)        { s->kreci = 0; s->czas = 0; }
  if (!s->kreci) return s->pwm = 0.0f;
  if (s->czas < ROZRUCH) return s->pwm = 1.0f;
  float a = rampa(we->t_radiator, T_START, T_PELNE), b = we->system_ok ? rampa(we->t_procesor, CPU_START, CPU_PELNE) : 0;
  float cel = PWM_MIN + (1.0f - PWM_MIN) * (a > b ? a : b);
  if (s->pwm > cel) { float d = s->pwm - 0.02f; cel = d > cel ? d : cel; }   /* zwalnia łagodnie, bez skoków hałasu */
  s->bez_obrotow = we->obroty < 100 ? s->bez_obrotow + 1 : 0;
  s->awaria = s->bez_obrotow >= 5;                                     /* stoi mimo polecenia: zgłoś i próbuj na pełnych */
  return s->pwm = s->awaria ? 1.0f : cel;
}
