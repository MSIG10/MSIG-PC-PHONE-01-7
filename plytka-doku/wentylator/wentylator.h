/* MSIG Dock: kiedy wentylator ma się kręcić. Licencja MIT. */
#ifndef WENTYLATOR_H
#define WENTYLATOR_H
#include <stdint.h>
typedef struct {            /* wejścia, odczyt co 1 s */
  float t_radiator;         /* °C z czujnika NTC na radiatorze */
  int   ntc_ok;             /* 0: czujnik odłączony albo zwarty */
  float t_procesor;         /* °C z systemu przez USB, jeśli jest */
  int   system_ok;          /* 1: odczyt z systemu młodszy niż 5 s */
  float obroty;             /* obr/min z wentylatora */
} went_we;
typedef struct { int kreci; uint32_t czas; uint32_t bez_obrotow; int awaria; float pwm; } went_stan;
void  went_start(went_stan *s);
float went_krok(went_stan *s, const went_we *we);   /* wypełnienie PWM 0 do 1, 25 kHz, otwarty dren */
#endif
