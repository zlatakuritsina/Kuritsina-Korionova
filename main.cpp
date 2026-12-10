#include <fstream>
#include <iomanip>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>

#include "EulerIntegrator.h"
#include "Integrator.h"
#include "Physics.h"
#include "RK4Integrator.h"

namespace {

std::unique_ptr<Integrator> createIntegrator(const std::string& method) {
    if (method == "rk4") {
        return std::make_unique<RK4Integrator>();
    }
    if (method == "euler") {
        return std::make_unique<EulerIntegrator>();
    }
    throw std::invalid_argument("Неизвестный метод интегрирования: " + method);
}

void printHelp() {
    std::cout << "Симулятор движения тела в системе Земля-Солнце (точки Лагранжа)\n"
              << "Использование: lagrange_sim [опции]\n"
              << "  -r, --radius <число>   Полярный радиус r (в а.е.)\n"
              << "  -a, --angle <число>    Полярный угол theta (в градусах)\n"
              << "      --vx <число>       Начальная скорость Vx\n"
              << "      --vy <число>       Начальная скорость Vy\n"
              << "  -t, --time <число>     Время симуляции\n"
              << "      --dt <число>       Шаг интегрирования по времени\n"
              << "  -m, --method <метод>   Метод интегрирования: rk4 или euler\n"
              << "  -o, --out <файл>       Имя выходного CSV-файла\n"
              << "  -h, --help             Показать эту справку\n";
}

} // namespace

int main(int argc, char** argv) {
    // Координаты точки Лагранжа L4 по умолчанию
    double r = 0.9999985;
    double theta_deg = 60.00015;
    double vx = 0.0;
    double vy = 0.0;
    double total_time = 20.0;
    double dt = 0.001;
    std::string method = "rk4";
    std::string output_file = "trajectory.csv";

    try {
        for (int i = 1; i < argc; ++i) {
            std::string arg = argv[i];
            if (arg == "-h" || arg == "--help") {
                printHelp();
                return 0;
            }
            if (i + 1 >= argc) {
                throw std::invalid_argument("Не указано значение для параметра: " + arg);
            }
            std::string val = argv[++i];
            if (arg == "-r" || arg == "--radius") {
                r = std::stod(val);
            } else if (arg == "-a" || arg == "--angle") {
                theta_deg = std::stod(val);
            } else if (arg == "--vx") {
                vx = std::stod(val);
            } else if (arg == "--vy") {
                vy = std::stod(val);
            } else if (arg == "-t" || arg == "--time") {
                total_time = std::stod(val);
            } else if (arg == "--dt") {
                dt = std::stod(val);
            } else if (arg == "-m" || arg == "--method") {
                if (val != "rk4" && val != "euler") {
                    throw std::invalid_argument("Метод должен быть rk4 или euler");
                }
                method = val;
            } else if (arg == "-o" || arg == "--out") {
                output_file = val;
            } else {
                throw std::invalid_argument("Неизвестный параметр: " + arg);
            }
        }

        if (dt <= 0.0 || total_time <= 0.0) {
            throw std::invalid_argument("Время и шаг dt должны быть больше нуля.");
        }

        const System system;
        const auto integrator = createIntegrator(method);

        // Переводим входные полярные координаты в декартовы
        const Vec2<double> start_pos = System::polarToCartesian(r, theta_deg);
        State current_state{start_pos, {vx, vy}};

        std::ofstream out(output_file);
        if (!out.is_open()) {
            throw std::runtime_error("Не удалось создать файл: " + output_file);
        }

        out << "t,x,y,vx,vy\n";
        out << std::fixed << std::setprecision(8);

        double t = 0.0;
        std::size_t step_count = 0;

        while (t <= total_time) {
            if (step_count % 10 == 0) {
                out << t << ','
                    << current_state.pos.x << ','
                    << current_state.pos.y << ','
                    << current_state.vel.x << ','
                    << current_state.vel.y << '\n';
            }

            current_state = integrator->step(system, current_state, dt);
            t += dt;
            ++step_count;
        }

        const double drift = (current_state.pos - start_pos).length();
        std::cout << "Расчет завершен (метод: " << method << ")!\n"
                  << "Старт:  (" << start_pos.x << ", " << start_pos.y << ")\n"
                  << "Финиш:  (" << current_state.pos.x << ", " << current_state.pos.y << ")\n"
                  << "Сдвиг от точки старта: " << drift << " а.е.\n";

    } catch (const std::exception& ex) {
        std::cerr << "Ошибка: " << ex.what() << "\n";
        return 1;
    }

    return 0;
}
