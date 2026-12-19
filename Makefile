TARGET = BattleZone
OBJS = battlezone.o

CFLAGS = -O2 -G0 -Wall
CXXFLAGS = $(CFLAGS) -fno-exceptions -fno-rtti
ASFLAGS = $(CFLAGS)

LIBDIR =
LIBS = -lpspgu -lpspdisplay -lpspge -lpspctrl -lm

EXTRA_TARGETS = EBOOT.PBP
PSP_EBOOT_TITLE = Battle Zone Football
PSP_EBOOT_ICON = ICON0.PNG
PSP_EBOOT_PIC1 = PIC1.PNG

PSPSDK = $(shell psp-config --pspsdk-path)
include $(PSPSDK)/lib/build.mak

# recompila o main.o quando as imagens mudam (elas vao dentro do EBOOT)
battlezone.o: assets/capa.raw assets/capa_loading.raw assets/menu.raw assets/selecao_animes.raw assets/start.raw
